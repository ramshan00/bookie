---
sidebar_position: 1
---

# Voice Commands with OpenAI Whisper

## Overview

Voice interaction is a crucial component for natural human-robot interaction, especially for humanoid robots that are designed to work alongside humans. OpenAI's Whisper is a state-of-the-art speech recognition model that can transcribe speech to text with high accuracy. This module covers how to integrate Whisper with humanoid robots to enable voice command recognition and processing, creating more intuitive human-robot interaction.

## Introduction to OpenAI Whisper

Whisper is a general-purpose speech recognition model developed by OpenAI. It demonstrates a strong ability to handle various accents, background noise, and technical language. For humanoid robots, Whisper provides:

1. **Multilingual Support**: Recognition in multiple languages
2. **Robustness**: Performance in noisy environments
3. **Accuracy**: High transcription accuracy across domains
4. **Real-time Capabilities**: Options for streaming recognition
5. **Customization**: Ability to fine-tune for specific applications

### Whisper Model Variants

Whisper comes in several sizes with different performance characteristics:

- **tiny**: 39M parameters, fastest but least accurate
- **base**: 74M parameters, good balance of speed and accuracy
- **small**: 244M parameters, better accuracy
- **medium**: 769M parameters, high accuracy
- **large**: 1550M parameters, highest accuracy, slowest

## Setting Up Whisper for Robotics

### Installation and Dependencies

```bash
# Install Whisper and related dependencies
pip install openai-whisper
pip install torch torchaudio
pip install pyaudio  # For audio input
pip install soundfile  # For audio file handling
```

### Basic Whisper Integration

```python
import whisper
import torch
import pyaudio
import wave
import numpy as np
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from audio_common_msgs.msg import AudioData

class WhisperVoiceProcessor(Node):
    def __init__(self):
        super().__init__('whisper_voice_processor')

        # Load Whisper model
        self.model = whisper.load_model("base")  # Choose appropriate size

        # Audio parameters
        self.sample_rate = 16000
        self.chunk_size = 1024
        self.audio_format = pyaudio.paInt16
        self.channels = 1

        # Initialize PyAudio
        self.pyaudio_instance = pyaudio.PyAudio()

        # Publishers and subscribers
        self.transcript_pub = self.create_publisher(String, '/voice_transcript', 10)
        self.command_pub = self.create_publisher(String, '/voice_command', 10)

        # Start audio recording
        self.start_audio_recording()

    def start_audio_recording(self):
        """Start continuous audio recording for voice commands"""
        self.stream = self.pyaudio_instance.open(
            format=self.audio_format,
            channels=self.channels,
            rate=self.sample_rate,
            input=True,
            frames_per_buffer=self.chunk_size
        )

        # Create a timer to process audio periodically
        self.audio_timer = self.create_timer(0.1, self.process_audio_chunk)

    def process_audio_chunk(self):
        """Process a chunk of audio and perform speech recognition"""
        # Read audio data
        audio_data = self.stream.read(self.chunk_size, exception_on_overflow=False)

        # Convert to numpy array
        audio_array = np.frombuffer(audio_data, dtype=np.int16)
        audio_float = audio_array.astype(np.float32) / 32768.0  # Normalize to [-1, 1]

        # Perform speech recognition if we have enough audio
        if len(audio_float) > 0:
            # Convert to tensor
            audio_tensor = torch.from_numpy(audio_float)

            # Transcribe using Whisper
            result = self.model.transcribe(audio_tensor.numpy())

            if result['text'].strip():  # Only publish if there's text
                self.process_transcript(result['text'])

    def process_transcript(self, transcript):
        """Process the transcribed text and extract commands"""
        self.get_logger().info(f"Transcribed: {transcript}")

        # Publish the raw transcript
        transcript_msg = String()
        transcript_msg.data = transcript
        self.transcript_pub.publish(transcript_msg)

        # Parse for commands
        command = self.parse_command(transcript)
        if command:
            cmd_msg = String()
            cmd_msg.data = command
            self.command_pub.publish(cmd_msg)

    def parse_command(self, transcript):
        """Parse the transcript to extract robot commands"""
        transcript_lower = transcript.lower().strip()

        # Define command patterns
        command_patterns = {
            'move_forward': ['move forward', 'go forward', 'walk forward', 'step forward'],
            'move_backward': ['move backward', 'go backward', 'walk backward', 'step backward'],
            'turn_left': ['turn left', 'rotate left', 'pivot left'],
            'turn_right': ['turn right', 'rotate right', 'pivot right'],
            'stop': ['stop', 'halt', 'freeze', 'stand still'],
            'wave': ['wave', 'wave hello', 'say hello', 'greet'],
            'dance': ['dance', 'do a dance', 'move to music'],
            'follow_me': ['follow me', 'come with me', 'follow'],
            'take_object': ['take', 'grab', 'pick up', 'get'],
            'bring_object': ['bring', 'deliver', 'carry to'],
        }

        for command, patterns in command_patterns.items():
            for pattern in patterns:
                if pattern in transcript_lower:
                    return command

        return None
```

## Advanced Whisper Configuration

### Real-time Streaming with Whisper

For real-time voice command processing, we need to implement streaming capabilities:

```python
import queue
import threading
import time
from collections import deque

class StreamingWhisperProcessor(Node):
    def __init__(self):
        super().__init__('streaming_whisper_processor')

        # Load model with specific settings for streaming
        self.model = whisper.load_model("small")

        # Audio settings
        self.sample_rate = 16000
        self.chunk_duration = 1.0  # Process 1 second chunks
        self.chunk_size = int(self.sample_rate * self.chunk_duration)

        # Audio buffer for streaming
        self.audio_buffer = deque(maxlen=int(self.sample_rate * 5))  # 5 seconds buffer

        # Initialize audio recording
        self.audio_queue = queue.Queue()
        self.setup_audio_streaming()

        # Publishers
        self.transcript_pub = self.create_publisher(String, '/voice_transcript', 10)
        self.command_pub = self.create_publisher(String, '/voice_command', 10)

        # Start processing thread
        self.processing_thread = threading.Thread(target=self.process_audio_stream, daemon=True)
        self.processing_thread.start()

    def setup_audio_streaming(self):
        """Setup audio streaming with PyAudio"""
        self.pyaudio_instance = pyaudio.PyAudio()

        self.stream = self.pyaudio_instance.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=self.sample_rate,
            input=True,
            frames_per_buffer=1024,
            stream_callback=self.audio_callback
        )

        self.stream.start_stream()

    def audio_callback(self, in_data, frame_count, time_info, status):
        """Audio callback for continuous recording"""
        # Add audio data to queue
        self.audio_queue.put(in_data)
        return (None, pyaudio.paContinue)

    def process_audio_stream(self):
        """Process audio stream in a separate thread"""
        while rclpy.ok():
            try:
                # Get audio data from queue
                audio_data = self.audio_queue.get(timeout=0.1)

                # Convert to numpy array
                audio_array = np.frombuffer(audio_data, dtype=np.int16)
                audio_float = audio_array.astype(np.float32) / 32768.0

                # Add to buffer
                for sample in audio_float:
                    self.audio_buffer.append(sample)

                # Process when buffer has enough data
                if len(self.audio_buffer) >= self.chunk_size:
                    # Convert buffer to numpy array
                    audio_chunk = np.array(self.audio_buffer)

                    # Perform transcription
                    result = self.model.transcribe(audio_chunk, language='en')

                    if result['text'].strip():
                        self.process_transcript(result['text'])

                        # Clear buffer after processing to avoid repetition
                        self.audio_buffer.clear()

            except queue.Empty:
                continue
            except Exception as e:
                self.get_logger().error(f"Error in audio processing: {e}")
                continue
```

## Voice Command Processing Pipeline

### Natural Language Understanding

Beyond simple transcription, we need to understand the intent behind voice commands:

```python
import re
from typing import Dict, List, Tuple

class VoiceCommandProcessor:
    def __init__(self):
        self.command_patterns = self.define_command_patterns()
        self.entity_extractors = self.define_entity_extractors()

    def define_command_patterns(self):
        """Define patterns for different types of commands"""
        return {
            'navigation': {
                'move_to': [
                    r'move to (.+)',
                    r'go to (.+)',
                    r'go to the (.+)',
                    r'walk to (.+)',
                    r'navigate to (.+)'
                ],
                'move_direction': [
                    r'move (forward|backward|left|right)',
                    r'go (forward|backward|left|right)',
                    r'walk (forward|backward|left|right)',
                    r'turn (left|right)',
                    r'rotate (left|right)'
                ]
            },
            'manipulation': {
                'pick_up': [
                    r'pick up (.+)',
                    r'grab (.+)',
                    r'take (.+)',
                    r'get (.+)'
                ],
                'place': [
                    r'put (.+) in (.+)',
                    r'place (.+) on (.+)',
                    r'put (.+) at (.+)'
                ]
            },
            'interaction': {
                'greet': [
                    r'hello',
                    r'hi',
                    r'hey',
                    r'good morning',
                    r'good afternoon'
                ],
                'introduce': [
                    r'tell me about yourself',
                    r'who are you',
                    r'what can you do'
                ]
            }
        }

    def define_entity_extractors(self):
        """Define patterns to extract named entities"""
        return {
            'locations': [
                r'kitchen', r'living room', r'bedroom', r'bathroom',
                r'office', r'dining room', r'garage', r'garden'
            ],
            'objects': [
                r'cup', r'book', r'phone', r'bottle', r'table',
                r'chair', r'ball', r'toy'
            ],
            'people': [
                r'john', r'mary', r'david', r'sarah', r'tom',
                r'person', r'man', r'woman', r'child'
            ]
        }

    def parse_command(self, transcript: str) -> Dict:
        """Parse transcript to extract command and entities"""
        transcript_lower = transcript.lower().strip()

        # Initialize result
        result = {
            'command_type': None,
            'command_action': None,
            'entities': {},
            'confidence': 0.0
        }

        # Match command patterns
        for cmd_type, cmd_patterns in self.command_patterns.items():
            for action, patterns in cmd_patterns.items():
                for pattern in patterns:
                    match = re.search(pattern, transcript_lower)
                    if match:
                        result['command_type'] = cmd_type
                        result['command_action'] = action
                        result['entities']['args'] = match.groups()
                        result['confidence'] = 0.9  # High confidence for pattern match
                        return result

        # If no pattern matches, return basic result
        result['command_action'] = 'unknown'
        result['entities']['raw'] = transcript
        return result

    def extract_entities(self, transcript: str) -> Dict[str, List[str]]:
        """Extract named entities from transcript"""
        entities = {}
        transcript_lower = transcript.lower()

        for entity_type, patterns in self.entity_extractors.items():
            found_entities = []
            for pattern in patterns:
                if re.search(pattern, transcript_lower):
                    found_entities.append(pattern)
            if found_entities:
                entities[entity_type] = found_entities

        return entities
```

## Integration with ROS 2

### Voice Command Node

```python
class VoiceCommandNode(Node):
    def __init__(self):
        super().__init__('voice_command_node')

        # Initialize Whisper processor
        self.whisper_processor = StreamingWhisperProcessor()
        self.command_parser = VoiceCommandProcessor()

        # Robot command publishers
        self.cmd_vel_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.joint_cmd_pub = self.create_publisher(Float64MultiArray, '/joint_commands', 10)

        # Subscribe to voice transcripts
        self.transcript_sub = self.create_subscription(
            String,
            '/voice_transcript',
            self.transcript_callback,
            10
        )

        # Subscribe to voice commands
        self.voice_cmd_sub = self.create_subscription(
            String,
            '/voice_command',
            self.voice_command_callback,
            10
        )

        # Robot state
        self.robot_state = {
            'position': [0.0, 0.0, 0.0],
            'orientation': [0.0, 0.0, 0.0, 1.0],
            'current_task': None
        }

    def transcript_callback(self, msg):
        """Process transcribed speech"""
        transcript = msg.data

        # Parse the command
        parsed_command = self.command_parser.parse_command(transcript)

        if parsed_command['command_action'] != 'unknown':
            self.execute_command(parsed_command)

    def voice_command_callback(self, msg):
        """Process voice command directly"""
        command = msg.data

        # Map simple commands to robot actions
        command_map = {
            'move_forward': self.move_forward,
            'move_backward': self.move_backward,
            'turn_left': self.turn_left,
            'turn_right': self.turn_right,
            'stop': self.stop_robot,
            'wave': self.wave_gesture,
            'dance': self.dance_gesture,
        }

        if command in command_map:
            command_map[command]()

    def execute_command(self, parsed_command):
        """Execute the parsed command"""
        cmd_type = parsed_command['command_type']
        cmd_action = parsed_command['command_action']
        entities = parsed_command['entities']

        if cmd_type == 'navigation':
            if cmd_action == 'move_direction':
                direction = entities['args'][0] if 'args' in entities else 'forward'
                self.execute_navigation_command(direction)
            elif cmd_action == 'move_to':
                location = entities['args'][0] if 'args' in entities else 'unknown'
                self.navigate_to_location(location)

        elif cmd_type == 'manipulation':
            if cmd_action == 'pick_up':
                obj = entities['args'][0] if 'args' in entities else 'object'
                self.pick_up_object(obj)

        elif cmd_type == 'interaction':
            if cmd_action == 'greet':
                self.greet_user()
            elif cmd_action == 'introduce':
                self.introduce_robot()

    def execute_navigation_command(self, direction):
        """Execute navigation commands"""
        twist = Twist()

        if direction == 'forward':
            twist.linear.x = 0.2
        elif direction == 'backward':
            twist.linear.x = -0.2
        elif direction == 'left':
            twist.angular.z = 0.5
        elif direction == 'right':
            twist.angular.z = -0.5

        self.cmd_vel_pub.publish(twist)

    def move_forward(self):
        """Move robot forward"""
        twist = Twist()
        twist.linear.x = 0.2
        self.cmd_vel_pub.publish(twist)

    def move_backward(self):
        """Move robot backward"""
        twist = Twist()
        twist.linear.x = -0.2
        self.cmd_vel_pub.publish(twist)

    def turn_left(self):
        """Turn robot left"""
        twist = Twist()
        twist.angular.z = 0.5
        self.cmd_vel_pub.publish(twist)

    def turn_right(self):
        """Turn robot right"""
        twist = Twist()
        twist.angular.z = -0.5
        self.cmd_vel_pub.publish(twist)

    def stop_robot(self):
        """Stop robot movement"""
        twist = Twist()
        self.cmd_vel_pub.publish(twist)

    def wave_gesture(self):
        """Perform waving gesture"""
        # Send joint commands for waving
        cmd_msg = Float64MultiArray()
        # Simplified example - in practice, send proper joint angles
        cmd_msg.data = [0.0, 1.5, 0.0, 0.0, 0.0, 0.0]  # Example joint positions
        self.joint_cmd_pub.publish(cmd_msg)

    def dance_gesture(self):
        """Perform dancing gesture"""
        # Send sequence of joint commands for dancing
        # This would involve more complex movement patterns
        pass

    def navigate_to_location(self, location):
        """Navigate to a specific location"""
        # In practice, this would use Nav2 to navigate to predefined locations
        # For now, we'll just move in a general direction
        self.get_logger().info(f"Navigating to {location}")

        # Example: Move forward for 2 seconds to simulate navigation
        twist = Twist()
        twist.linear.x = 0.2
        self.cmd_vel_pub.publish(twist)

        # Stop after 2 seconds
        self.create_timer(2.0, self.stop_robot)

    def pick_up_object(self, obj_name):
        """Attempt to pick up an object"""
        self.get_logger().info(f"Attempting to pick up {obj_name}")
        # This would integrate with manipulation stack
        pass

    def greet_user(self):
        """Greet the user"""
        self.get_logger().info("Hello! How can I help you?")
        # This might trigger a speaking action or LED indication
        self.wave_gesture()

    def introduce_robot(self):
        """Introduce the robot"""
        self.get_logger().info("I am a humanoid robot designed to assist with various tasks.")
        # This might trigger a speaking action
        pass
```

## Noise Reduction and Audio Enhancement

### Audio Preprocessing for Robotics

Robots often operate in noisy environments, requiring audio preprocessing:

```python
import webrtcvad  # WebRTC Voice Activity Detection
from scipy import signal

class AudioPreprocessor:
    def __init__(self):
        # Initialize WebRTC VAD
        self.vad = webrtcvad.Vad()
        self.vad.set_mode(1)  # Aggressiveness mode (0-3)

        # Audio parameters
        self.sample_rate = 16000
        self.frame_duration = 30  # ms
        self.frame_size = int(self.sample_rate * self.frame_duration / 1000)

        # Noise reduction parameters
        self.noise_threshold = 0.01

    def detect_voice_activity(self, audio_data):
        """Detect if voice is present in audio chunk"""
        # Convert to bytes if needed
        if isinstance(audio_data, np.ndarray):
            audio_bytes = (audio_data * 32767).astype(np.int16).tobytes()
        else:
            audio_bytes = audio_data

        # Check voice activity
        try:
            return self.vad.is_speech(audio_bytes, self.sample_rate)
        except:
            return False

    def reduce_noise(self, audio_data):
        """Apply basic noise reduction"""
        # Apply a simple high-pass filter to remove low-frequency noise
        b, a = signal.butter(4, 100 / (self.sample_rate / 2), btype='high')
        filtered_audio = signal.filtfilt(b, a, audio_data)

        # Apply noise gating
        audio_energy = np.sqrt(np.mean(audio_data**2))
        if audio_energy < self.noise_threshold:
            return np.zeros_like(audio_data)

        return filtered_audio

    def preprocess_audio(self, raw_audio):
        """Complete audio preprocessing pipeline"""
        # Apply noise reduction
        clean_audio = self.reduce_noise(raw_audio)

        # Detect voice activity
        has_voice = self.detect_voice_activity(clean_audio)

        if has_voice:
            return clean_audio
        else:
            return np.zeros_like(raw_audio)  # Return silence if no voice detected
```

## Integration with Humanoid Robot Systems

### Multi-modal Interaction

Combine voice commands with other interaction modalities:

```python
class MultiModalVoiceInterface(Node):
    def __init__(self):
        super().__init__('multi_modal_voice_interface')

        # Initialize components
        self.voice_processor = StreamingWhisperProcessor()
        self.audio_preprocessor = AudioPreprocessor()
        self.command_parser = VoiceCommandProcessor()

        # Subscribe to multiple sensor inputs
        self.audio_sub = self.create_subscription(
            AudioData,
            '/microphone/audio',
            self.audio_callback,
            10
        )

        self.camera_sub = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.camera_callback,
            10
        )

        self.imu_sub = self.create_subscription(
            Imu,
            '/imu',
            self.imu_callback,
            10
        )

        # Publishers for robot actions
        self.cmd_vel_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.speech_pub = self.create_publisher(String, '/speech_output', 10)

        # Context tracking
        self.context = {
            'last_voice_command': '',
            'current_objects_in_view': [],
            'robot_pose': None,
            'user_attention': True
        }

    def audio_callback(self, msg):
        """Process audio input with context awareness"""
        # Convert audio message to numpy array
        audio_data = np.frombuffer(msg.data, dtype=np.int16)
        audio_float = audio_data.astype(np.float32) / 32768.0

        # Preprocess audio
        processed_audio = self.audio_preprocessor.preprocess_audio(audio_float)

        # Only process if voice activity detected
        if self.audio_preprocessor.detect_voice_activity(processed_audio):
            # Transcribe using Whisper
            result = self.voice_processor.model.transcribe(processed_audio)

            if result['text'].strip():
                self.process_voice_command_with_context(result['text'])

    def camera_callback(self, msg):
        """Process camera input to identify objects for context"""
        # In practice, this would run object detection
        # For now, we'll just update context placeholder
        pass

    def imu_callback(self, msg):
        """Update robot orientation for context"""
        self.context['robot_pose'] = {
            'orientation': [msg.orientation.x, msg.orientation.y, msg.orientation.z, msg.orientation.w]
        }

    def process_voice_command_with_context(self, transcript):
        """Process voice command with environmental context"""
        self.get_logger().info(f"Voice command: {transcript}")

        # Parse command
        parsed_command = self.command_parser.parse_command(transcript)

        # Apply context to refine command interpretation
        contextual_command = self.apply_context_to_command(parsed_command, self.context)

        # Execute refined command
        self.execute_contextual_command(contextual_command)

        # Update context
        self.context['last_voice_command'] = transcript

    def apply_context_to_command(self, command, context):
        """Apply environmental context to refine command interpretation"""
        # Example: If user says "go there" but doesn't specify where,
        # use visual context to determine target
        if command['command_action'] == 'move_to' and command['entities'].get('args', [''])[0] == 'there':
            # Use camera data to determine "there" based on user pointing or gaze
            # This is a simplified example
            command['entities']['args'] = ['detected_object_position']

        return command

    def execute_contextual_command(self, command):
        """Execute command with contextual awareness"""
        # Execute based on command and context
        if command['command_type'] == 'navigation':
            self.execute_navigation_command(command['command_action'], command['entities'])
        elif command['command_type'] == 'interaction':
            self.execute_interaction_command(command['command_action'], command['entities'])

        # Provide feedback to user
        feedback_msg = String()
        feedback_msg.data = f"Executing: {command['command_action']}"
        self.speech_pub.publish(feedback_msg)
```

## Practical Exercise: Voice-Controlled Humanoid Robot

Create a complete voice-controlled humanoid system:

1. Implement Whisper-based speech recognition
2. Create natural language command parsing
3. Integrate with robot control systems
4. Add noise reduction and voice activity detection
5. Test with various voice commands

```python
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Twist
from sensor_msgs.msg import AudioData
import whisper
import pyaudio
import numpy as np
import threading
import queue

class VoiceControlledHumanoid(Node):
    def __init__(self):
        super().__init__('voice_controlled_humanoid')

        # Initialize Whisper model
        self.get_logger().info("Loading Whisper model...")
        self.model = whisper.load_model("base")
        self.get_logger().info("Whisper model loaded successfully")

        # Audio parameters
        self.sample_rate = 16000
        self.chunk_size = 1024
        self.audio_format = pyaudio.paInt16
        self.channels = 1

        # Initialize PyAudio
        self.pyaudio_instance = pyaudio.PyAudio()

        # Publishers
        self.cmd_vel_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.speech_pub = self.create_publisher(String, '/tts_input', 10)
        self.status_pub = self.create_publisher(String, '/voice_status', 10)

        # Voice command patterns
        self.command_patterns = {
            'move_forward': ['move forward', 'go forward', 'walk forward', 'step forward'],
            'move_backward': ['move backward', 'go backward', 'walk backward'],
            'turn_left': ['turn left', 'rotate left', 'pivot left'],
            'turn_right': ['turn right', 'rotate right', 'pivot right'],
            'stop': ['stop', 'halt', 'freeze', 'stand still'],
            'wave': ['wave', 'wave hello', 'say hello'],
            'hello': ['hello', 'hi', 'hey', 'good morning'],
            'dance': ['dance', 'do a dance', 'move to music'],
            'follow': ['follow me', 'follow', 'come with me'],
        }

        # Audio recording setup
        self.audio_queue = queue.Queue()
        self.setup_audio_recording()

        # Start processing thread
        self.processing_thread = threading.Thread(target=self.process_audio, daemon=True)
        self.processing_thread.start()

        # Status tracking
        self.last_command_time = self.get_clock().now()
        self.active_listening = True

        # Publish status
        status_msg = String()
        status_msg.data = "Voice control system initialized"
        self.status_pub.publish(status_msg)

        self.get_logger().info("Voice control system initialized")

    def setup_audio_recording(self):
        """Setup audio recording with PyAudio"""
        self.stream = self.pyaudio_instance.open(
            format=self.audio_format,
            channels=self.channels,
            rate=self.sample_rate,
            input=True,
            frames_per_buffer=self.chunk_size
        )

        # Start audio stream
        self.stream.start_stream()

        # Start audio reading thread
        self.audio_thread = threading.Thread(target=self.read_audio, daemon=True)
        self.audio_thread.start()

    def read_audio(self):
        """Read audio data in a separate thread"""
        while rclpy.ok():
            try:
                audio_data = self.stream.read(self.chunk_size, exception_on_overflow=False)
                self.audio_queue.put(audio_data)
            except Exception as e:
                self.get_logger().error(f"Audio read error: {e}")
                break

    def process_audio(self):
        """Process audio for voice commands"""
        audio_buffer = []
        buffer_duration = 2.0  # 2 seconds of audio to process
        buffer_size = int(self.sample_rate * buffer_duration)

        while rclpy.ok():
            try:
                # Collect audio data
                while len(audio_buffer) < buffer_size:
                    try:
                        audio_data = self.audio_queue.get(timeout=0.1)
                        audio_array = np.frombuffer(audio_data, dtype=np.int16)
                        audio_buffer.extend(audio_array)
                    except queue.Empty:
                        continue

                # Convert to float and normalize
                audio_float = np.array(audio_buffer, dtype=np.float32) / 32768.0

                # Perform speech recognition
                result = self.model.transcribe(audio_float, language='en')

                if result['text'].strip():
                    self.process_voice_command(result['text'])

                # Clear buffer
                audio_buffer = []

            except Exception as e:
                self.get_logger().error(f"Audio processing error: {e}")
                audio_buffer = []

    def process_voice_command(self, transcript):
        """Process the transcribed voice command"""
        self.get_logger().info(f"Recognized: {transcript}")

        # Update status
        status_msg = String()
        status_msg.data = f"Recognized: {transcript}"
        self.status_pub.publish(status_msg)

        # Convert to lowercase for pattern matching
        transcript_lower = transcript.lower().strip()

        # Match command patterns
        for command, patterns in self.command_patterns.items():
            for pattern in patterns:
                if pattern in transcript_lower:
                    self.execute_robot_command(command)
                    return

        # If no command matched, publish as general text
        self.get_logger().info(f"No matching command found for: {transcript}")

    def execute_robot_command(self, command):
        """Execute the corresponding robot command"""
        self.get_logger().info(f"Executing command: {command}")

        twist = Twist()

        if command == 'move_forward':
            twist.linear.x = 0.2
            self.cmd_vel_pub.publish(twist)
            self.speak_response("Moving forward")

        elif command == 'move_backward':
            twist.linear.x = -0.2
            self.cmd_vel_pub.publish(twist)
            self.speak_response("Moving backward")

        elif command == 'turn_left':
            twist.angular.z = 0.5
            self.cmd_vel_pub.publish(twist)
            self.speak_response("Turning left")

        elif command == 'turn_right':
            twist.angular.z = -0.5
            self.cmd_vel_pub.publish(twist)
            self.speak_response("Turning right")

        elif command == 'stop':
            self.cmd_vel_pub.publish(Twist())  # Stop command
            self.speak_response("Stopping")

        elif command == 'wave':
            # This would trigger a wave gesture
            self.speak_response("Waving hello")

        elif command == 'hello':
            self.speak_response("Hello! How can I help you?")

        elif command == 'dance':
            self.speak_response("I would dance, but I need to work on my moves!")

        elif command == 'follow':
            self.speak_response("I'm ready to follow you")

    def speak_response(self, text):
        """Publish text for TTS"""
        tts_msg = String()
        tts_msg.data = text
        self.speech_pub.publish(tts_msg)

def main(args=None):
    rclpy.init(args=args)
    voice_control_node = VoiceControlledHumanoid()

    try:
        rclpy.spin(voice_control_node)
    except KeyboardInterrupt:
        pass
    finally:
        voice_control_node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Performance Optimization

### Efficient Whisper Usage

For real-time robotics applications, optimize Whisper usage:

```yaml
# Configuration for efficient Whisper usage
whisper_voice_processor:
  ros__parameters:
    model_size: "base"  # Balance between accuracy and speed
    sample_rate: 16000  # Standard rate for efficiency
    processing_interval: 2.0  # Process every 2 seconds
    language: "en"  # Specify language for better accuracy
    initial_prompt: "Humanoid robot commands: move forward, turn left, stop, wave."  # Context prompt
    suppress_tokens: [-1]  # Suppress timestamps
```

### Resource Management

```python
class EfficientWhisperProcessor:
    def __init__(self):
        # Load model once and keep in memory
        self.model = whisper.load_model("base")

        # Use GPU if available
        if torch.cuda.is_available():
            self.model = self.model.cuda()

        # Audio processing parameters
        self.sample_rate = 16000
        self.processing_interval = 2.0  # seconds
        self.min_audio_energy = 0.01   # Minimum energy to process

        # Processing state
        self.last_processing_time = 0
        self.audio_buffer = []

    def should_process_audio(self, audio_data):
        """Determine if audio should be processed"""
        current_time = time.time()

        # Check if enough time has passed
        if current_time - self.last_processing_time < self.processing_interval:
            return False

        # Check audio energy level
        energy = np.sqrt(np.mean(audio_data**2))
        if energy < self.min_audio_energy:
            return False

        return True
```

## Troubleshooting Common Issues

### Audio Quality Problems
- Check microphone placement and quality
- Verify sample rate compatibility
- Test in various acoustic environments
- Implement proper noise reduction

### Recognition Accuracy
- Use appropriate model size for your hardware
- Provide context prompts to improve accuracy
- Implement command confirmation for critical actions
- Consider domain-specific fine-tuning

### Performance Issues
- Optimize processing frequency
- Use smaller model sizes if needed
- Implement efficient audio buffering
- Monitor CPU/GPU usage

## Summary

Voice commands with OpenAI Whisper enable natural human-robot interaction for humanoid robots. By implementing proper audio preprocessing, command parsing, and integration with robot control systems, we can create intuitive voice-controlled robots. The next module will cover LLM cognitive planning to give robots higher-level reasoning capabilities.