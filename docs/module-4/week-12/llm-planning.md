---
sidebar_position: 2
---

# LLM Cognitive Planning

## Overview

Large Language Models (LLMs) have revolutionized the field of artificial intelligence, providing unprecedented capabilities for natural language understanding and reasoning. For humanoid robots, LLMs offer the potential for high-level cognitive planning, enabling robots to understand complex human instructions, reason about tasks, and generate sophisticated action sequences. This module covers how to integrate LLMs with humanoid robots for cognitive planning and decision-making.

## Introduction to LLMs in Robotics

Large Language Models represent a paradigm shift in how robots can understand and process natural language commands. Unlike traditional rule-based systems, LLMs can:

1. **Understand Context**: Interpret commands within environmental and situational context
2. **Reason About Tasks**: Break down complex instructions into executable steps
3. **Handle Ambiguity**: Resolve ambiguous commands using world knowledge
4. **Learn from Interaction**: Adapt to user preferences and communication styles
5. **Generalize Knowledge**: Apply learned concepts to novel situations

### Key LLM Architectures for Robotics

- **GPT Models**: Generative Pre-trained Transformers for open-ended responses
- **Instruction-Tuned Models**: Models fine-tuned for following instructions (e.g., GPT-3.5-turbo-instruct, Llama 2)
- **Specialized Models**: Domain-specific models optimized for particular tasks

## Cognitive Architecture for LLM Integration

### High-Level Planning Pipeline

```python
import openai
import json
import asyncio
from typing import Dict, List, Any
from dataclasses import dataclass
from enum import Enum

class TaskStatus(Enum):
    PENDING = "pending"
    PLANNING = "planning"
    EXECUTING = "executing"
    COMPLETED = "completed"
    FAILED = "failed"

@dataclass
class RobotState:
    """Represents the current state of the robot"""
    position: List[float]
    orientation: List[float]  # quaternion
    battery_level: float
    current_task: str
    available_actions: List[str]
    detected_objects: List[Dict[str, Any]]
    environment_map: str

@dataclass
class TaskPlan:
    """Represents a planned sequence of actions"""
    task_id: str
    description: str
    steps: List[Dict[str, Any]]
    status: TaskStatus
    estimated_duration: float

class LLMPoweredPlanner:
    def __init__(self, api_key: str, model: str = "gpt-3.5-turbo"):
        openai.api_key = api_key
        self.model = model
        self.robot_state = RobotState(
            position=[0.0, 0.0, 0.0],
            orientation=[0.0, 0.0, 0.0, 1.0],
            battery_level=1.0,
            current_task="idle",
            available_actions=[
                "move_to_location", "pick_up_object", "place_object",
                "navigate", "greet_user", "wait", "speak"
            ],
            detected_objects=[],
            environment_map="unknown"
        )

    async def generate_task_plan(self, natural_language_command: str) -> TaskPlan:
        """Generate a task plan from natural language command using LLM"""

        # Create a detailed prompt with context
        prompt = self._create_planning_prompt(natural_language_command)

        response = await openai.ChatCompletion.acreate(
            model=self.model,
            messages=[
                {"role": "system", "content": self._get_system_prompt()},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=1000,
            functions=self._get_available_functions(),
            function_call="auto"
        )

        # Parse the response and create task plan
        return self._parse_llm_response(response, natural_language_command)

    def _create_planning_prompt(self, command: str) -> str:
        """Create a detailed prompt for the LLM"""
        return f"""
        You are an advanced cognitive planner for a humanoid robot. Given the following command and robot state,
        generate a detailed task plan with specific actions that the robot can execute.

        Robot State:
        - Position: {self.robot_state.position}
        - Battery Level: {self.robot_state.battery_level}
        - Available Actions: {self.robot_state.available_actions}
        - Detected Objects: {self.robot_state.detected_objects}
        - Environment: {self.robot_state.environment_map}

        Command: "{command}"

        Please generate a step-by-step plan that breaks down this command into executable actions.
        Each action should be one of the available actions and include necessary parameters.
        Return the plan in JSON format with the following structure:
        {{
            "task_id": "unique_id",
            "description": "Brief description of the task",
            "steps": [
                {{
                    "action": "action_name",
                    "parameters": {{"param1": "value1", "param2": "value2"}},
                    "description": "What this step does"
                }}
            ],
            "estimated_duration": 0.0
        }}
        """

    def _get_system_prompt(self) -> str:
        """Get the system prompt for the LLM"""
        return """
        You are an advanced cognitive planner for a humanoid robot. Your role is to:
        1. Understand natural language commands from humans
        2. Generate detailed, executable task plans
        3. Consider the robot's current state and capabilities
        4. Break down complex tasks into simple, executable steps
        5. Account for environmental constraints and safety

        Always return your response in the specified JSON format. Be precise, safe, and considerate of the robot's physical limitations.
        """

    def _get_available_functions(self) -> List[Dict[str, Any]]:
        """Define available functions for the LLM"""
        return [
            {
                "name": "move_to_location",
                "description": "Move the robot to a specific location",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "x": {"type": "number", "description": "X coordinate"},
                        "y": {"type": "number", "description": "Y coordinate"},
                        "z": {"type": "number", "description": "Z coordinate (height)"},
                        "description": {"type": "string", "description": "Brief description of the destination"}
                    },
                    "required": ["x", "y", "z"]
                }
            },
            {
                "name": "pick_up_object",
                "description": "Pick up an object from the environment",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "object_name": {"type": "string", "description": "Name of the object to pick up"},
                        "object_id": {"type": "string", "description": "Unique identifier of the object"},
                        "location": {"type": "string", "description": "Where the object is located"}
                    },
                    "required": ["object_name", "object_id"]
                }
            },
            {
                "name": "place_object",
                "description": "Place an object at a specific location",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "object_name": {"type": "string", "description": "Name of the object to place"},
                        "x": {"type": "number", "description": "X coordinate for placement"},
                        "y": {"type": "number", "description": "Y coordinate for placement"},
                        "z": {"type": "number", "description": "Z coordinate for placement"}
                    },
                    "required": ["object_name", "x", "y", "z"]
                }
            },
            {
                "name": "navigate",
                "description": "Navigate to a general area or landmark",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "destination": {"type": "string", "description": "Destination name or description"},
                        "avoid_obstacles": {"type": "boolean", "default": True}
                    },
                    "required": ["destination"]
                }
            }
        ]

    def _parse_llm_response(self, response: Any, original_command: str) -> TaskPlan:
        """Parse the LLM response and create a TaskPlan"""
        # Extract the function call from the response
        message = response.choices[0].message

        if message.function_call:
            # Parse the function call arguments
            arguments = json.loads(message.function_call.arguments)
            steps = [arguments]  # Simplified - in practice, you'd have multiple steps
        else:
            # If no function call, parse as regular content
            content = message.content
            # Parse JSON from content (simplified)
            try:
                parsed_content = json.loads(content)
                steps = parsed_content.get("steps", [])
            except json.JSONDecodeError:
                steps = [{"action": "speak", "parameters": {"text": "I didn't understand the command"}}]

        return TaskPlan(
            task_id=f"task_{int(time.time())}",
            description=original_command,
            steps=steps,
            status=TaskStatus.PENDING,
            estimated_duration=0.0  # To be calculated based on steps
        )
```

## Context-Aware Planning

### Environmental Context Integration

LLMs need to understand the robot's environment to generate appropriate plans:

```python
class ContextAwarePlanner(LLMPoweredPlanner):
    def __init__(self, api_key: str):
        super().__init__(api_key)
        self.environment_context = {
            "room_layout": {},
            "object_locations": {},
            "navigation_waypoints": [],
            "safety_constraints": [],
            "user_preferences": {}
        }

    async def update_environment_context(self):
        """Update environmental context from sensors and mapping"""
        # In practice, this would integrate with:
        # - SLAM systems for mapping
        # - Object detection for object locations
        # - User interaction history for preferences
        # - Safety systems for constraints

        # Example update from simulated sensors
        self.environment_context = {
            "room_layout": {
                "kitchen": {"x": 5.0, "y": 3.0},
                "living_room": {"x": 2.0, "y": 1.0},
                "bedroom": {"x": 8.0, "y": 1.0}
            },
            "object_locations": {
                "red_cup": {"x": 2.5, "y": 1.2, "z": 0.8},
                "book": {"x": 3.0, "y": 1.1, "z": 0.8}
            },
            "navigation_waypoints": [
                {"name": "main_hall", "x": 0.0, "y": 0.0},
                {"name": "kitchen_entrance", "x": 4.0, "y": 2.0}
            ],
            "safety_constraints": [
                "avoid_stairs", "maintain_distance_from_people", "no_moving_objects_while_charging"
            ],
            "user_preferences": {
                "preferred_interaction_style": "polite",
                "movement_speed": "moderate"
            }
        }

    def _create_context_enriched_prompt(self, command: str) -> str:
        """Create a prompt enriched with environmental context"""
        return f"""
        You are an advanced cognitive planner for a humanoid robot. Consider the following environmental context:

        Current Environment:
        - Room Layout: {self.environment_context['room_layout']}
        - Object Locations: {self.environment_context['object_locations']}
        - Navigation Waypoints: {self.environment_context['navigation_waypoints']}
        - Safety Constraints: {self.environment_context['safety_constraints']}
        - User Preferences: {self.environment_context['user_preferences']}

        Robot State:
        - Current Position: {self.robot_state.position}
        - Battery Level: {self.robot_state.battery_level}
        - Available Actions: {self.robot_state.available_actions}

        Given the command: "{command}"

        Generate a detailed task plan that:
        1. Respects all safety constraints
        2. Utilizes known environmental features
        3. Considers user preferences
        4. Accounts for object locations when relevant
        5. Optimizes for efficiency while maintaining safety

        Return the plan in the specified JSON format with executable steps.
        """

    async def generate_context_aware_plan(self, command: str) -> TaskPlan:
        """Generate a plan considering environmental context"""
        await self.update_environment_context()
        prompt = self._create_context_enriched_prompt(command)

        response = await openai.ChatCompletion.acreate(
            model=self.model,
            messages=[
                {"role": "system", "content": self._get_system_prompt()},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=1500
        )

        return self._parse_llm_response(response, command)
```

## Task Decomposition and Reasoning

### Hierarchical Task Planning

LLMs can decompose complex tasks into hierarchical subtasks:

```python
class HierarchicalPlanner(ContextAwarePlanner):
    def __init__(self, api_key: str):
        super().__init__(api_key)
        self.task_decomposition_prompt = self._create_decomposition_prompt()

    def _create_decomposition_prompt(self) -> str:
        """Create a prompt for task decomposition"""
        return """
        You are a hierarchical task planner. Given a high-level task, break it down into:
        1. Main phases of the task
        2. Subtasks for each phase
        3. Primitive actions for each subtask

        For each level, consider:
        - Dependencies between tasks
        - Required resources and capabilities
        - Safety constraints
        - Environmental context

        Format your response as a hierarchical JSON structure:
        {
            "task": "high_level_task",
            "phases": [
                {
                    "phase_name": "name",
                    "description": "what this phase accomplishes",
                    "subtasks": [
                        {
                            "subtask_name": "name",
                            "description": "what this subtask does",
                            "primitive_actions": [
                                {
                                    "action": "action_name",
                                    "parameters": {...},
                                    "description": "what this action does"
                                }
                            ]
                        }
                    ]
                }
            ]
        }
        """

    async def decompose_task(self, high_level_task: str) -> Dict[str, Any]:
        """Decompose a high-level task into hierarchical structure"""
        prompt = f"{self.task_decomposition_prompt}\n\nHigh-level task: {high_level_task}"

        response = await openai.ChatCompletion.acreate(
            model=self.model,
            messages=[
                {"role": "system", "content": self._get_system_prompt()},
                {"role": "user", "content": prompt}
            ],
            temperature=0.4,
            max_tokens=2000
        )

        try:
            return json.loads(response.choices[0].message.content)
        except json.JSONDecodeError:
            return {"task": high_level_task, "phases": [], "error": "Failed to parse decomposition"}

    async def generate_hierarchical_plan(self, command: str) -> TaskPlan:
        """Generate a plan using hierarchical decomposition"""
        # First decompose the task
        decomposition = await self.decompose_task(command)

        # Then generate detailed steps for each subtask
        all_steps = []
        for phase in decomposition.get("phases", []):
            for subtask in phase.get("subtasks", []):
                for action in subtask.get("primitive_actions", []):
                    all_steps.append(action)

        return TaskPlan(
            task_id=f"hierarchical_{int(time.time())}",
            description=command,
            steps=all_steps,
            status=TaskStatus.PENDING,
            estimated_duration=self._estimate_duration(all_steps)
        )

    def _estimate_duration(self, steps: List[Dict[str, Any]]) -> float:
        """Estimate the duration of a task plan"""
        duration_map = {
            "move_to_location": 5.0,  # seconds
            "pick_up_object": 3.0,
            "place_object": 3.0,
            "navigate": 10.0,
            "greet_user": 2.0,
            "speak": 1.0
        }

        total_duration = 0.0
        for step in steps:
            action = step.get("action", "")
            total_duration += duration_map.get(action, 2.0)  # default to 2 seconds

        return total_duration
```

## Integration with Robot Control Systems

### Plan Execution and Monitoring

```python
import asyncio
from typing import Optional

class PlanExecutor:
    def __init__(self, robot_interface):
        self.robot_interface = robot_interface
        self.current_plan: Optional[TaskPlan] = None
        self.current_step_index = 0
        self.execution_status = TaskStatus.PENDING

    async def execute_plan(self, plan: TaskPlan) -> bool:
        """Execute a task plan step by step"""
        self.current_plan = plan
        self.current_step_index = 0
        self.execution_status = TaskStatus.EXECUTING

        for i, step in enumerate(plan.steps):
            self.current_step_index = i

            success = await self.execute_step(step)
            if not success:
                self.execution_status = TaskStatus.FAILED
                return False

        self.execution_status = TaskStatus.COMPLETED
        return True

    async def execute_step(self, step: Dict[str, Any]) -> bool:
        """Execute a single step of the plan"""
        action = step.get("action")
        parameters = step.get("parameters", {})

        try:
            if action == "move_to_location":
                return await self._execute_move_to_location(parameters)
            elif action == "pick_up_object":
                return await self._execute_pick_up_object(parameters)
            elif action == "place_object":
                return await self._execute_place_object(parameters)
            elif action == "navigate":
                return await self._execute_navigate(parameters)
            elif action == "greet_user":
                return await self._execute_greet_user(parameters)
            elif action == "speak":
                return await self._execute_speak(parameters)
            else:
                print(f"Unknown action: {action}")
                return False
        except Exception as e:
            print(f"Error executing step {step}: {e}")
            return False

    async def _execute_move_to_location(self, params: Dict[str, Any]) -> bool:
        """Execute move to location action"""
        x = params.get("x", 0.0)
        y = params.get("y", 0.0)
        z = params.get("z", 0.0)

        # Call robot's navigation system
        success = await self.robot_interface.move_to(x, y, z)
        return success

    async def _execute_pick_up_object(self, params: Dict[str, Any]) -> bool:
        """Execute pick up object action"""
        object_name = params.get("object_name")
        object_id = params.get("object_id")

        # Call robot's manipulation system
        success = await self.robot_interface.pick_up_object(object_name, object_id)
        return success

    async def _execute_place_object(self, params: Dict[str, Any]) -> bool:
        """Execute place object action"""
        object_name = params.get("object_name")
        x = params.get("x", 0.0)
        y = params.get("y", 0.0)
        z = params.get("z", 0.0)

        # Call robot's manipulation system
        success = await self.robot_interface.place_object(object_name, x, y, z)
        return success

    async def _execute_navigate(self, params: Dict[str, Any]) -> bool:
        """Execute navigate action"""
        destination = params.get("destination")
        avoid_obstacles = params.get("avoid_obstacles", True)

        # Call robot's navigation system
        success = await self.robot_interface.navigate_to(destination, avoid_obstacles)
        return success

    async def _execute_greet_user(self, params: Dict[str, Any]) -> bool:
        """Execute greet user action"""
        # Call robot's greeting behavior
        success = await self.robot_interface.greet_user()
        return success

    async def _execute_speak(self, params: Dict[str, Any]) -> bool:
        """Execute speak action"""
        text = params.get("text", "")

        # Call robot's speech system
        success = await self.robot_interface.speak(text)
        return success
```

## Real-Time Plan Adaptation

### Handling Unexpected Situations

LLMs can help robots adapt their plans when unexpected situations arise:

```python
class AdaptivePlanner(HierarchicalPlanner):
    def __init__(self, api_key: str):
        super().__init__(api_key)
        self.adaptation_prompt = self._create_adaptation_prompt()

    def _create_adaptation_prompt(self) -> str:
        """Create a prompt for plan adaptation"""
        return """
        You are an adaptive planner for a humanoid robot. The robot has encountered an unexpected situation during task execution.
        Based on the current situation and original task, generate an adapted plan that:
        1. Addresses the unexpected situation
        2. Maintains progress toward the original goal when possible
        3. Prioritizes safety
        4. Uses available alternative methods

        Original Task: {original_task}
        Current Situation: {current_situation}
        Available Actions: {available_actions}
        Robot State: {robot_state}

        Provide an adapted plan in JSON format with executable steps.
        """

    async def adapt_plan(self, original_task: str, current_situation: str) -> Optional[TaskPlan]:
        """Adapt the current plan based on unexpected situation"""
        prompt = self.adaptation_prompt.format(
            original_task=original_task,
            current_situation=current_situation,
            available_actions=self.robot_state.available_actions,
            robot_state=str(self.robot_state.__dict__)
        )

        try:
            response = await openai.ChatCompletion.acreate(
                model=self.model,
                messages=[
                    {"role": "system", "content": self._get_system_prompt()},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5,
                max_tokens=1000
            )

            return self._parse_llm_response(response, f"Adapted: {original_task}")
        except Exception as e:
            print(f"Error adapting plan: {e}")
            return None

    def _create_situation_assessment_prompt(self, situation: str) -> str:
        """Create a prompt for assessing the situation"""
        return f"""
        You are assessing a situation for a humanoid robot. The robot has encountered: "{situation}"

        Classify this situation and provide guidance:
        1. Category: (obstacle, equipment_failure, human_interaction, environmental_change, etc.)
        2. Urgency: (immediate, high, medium, low)
        3. Recommended action: (continue, pause, request help, adapt plan, abort)
        4. Safety considerations: any safety issues to consider

        Return your assessment in JSON format:
        {{
            "category": "category_name",
            "urgency": "urgency_level",
            "recommended_action": "action",
            "safety_considerations": ["consideration1", "consideration2"]
        }}
        """

    async def assess_situation(self, situation: str) -> Dict[str, Any]:
        """Assess an unexpected situation"""
        prompt = self._create_situation_assessment_prompt(situation)

        try:
            response = await openai.ChatCompletion.acreate(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a situation assessment expert for robotics."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=500
            )

            return json.loads(response.choices[0].message.content)
        except Exception as e:
            print(f"Error assessing situation: {e}")
            return {
                "category": "unknown",
                "urgency": "medium",
                "recommended_action": "pause",
                "safety_considerations": ["unknown situation"]
            }
```

## Practical Exercise: LLM-Powered Task Planning System

Create a complete LLM-powered cognitive planning system:

1. Implement context-aware planning
2. Create hierarchical task decomposition
3. Build plan execution and monitoring
4. Add real-time adaptation capabilities
5. Integrate with robot control systems

```python
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Pose
from sensor_msgs.msg import JointState
import asyncio
import openai
import json
import time
from typing import Dict, List, Any, Optional

class LLMCognitivePlannerNode(Node):
    def __init__(self):
        super().__init__('llm_cognitive_planner')

        # Initialize LLM planner
        api_key = self.declare_parameter('openai_api_key', '').get_parameter_value().string_value
        if not api_key:
            self.get_logger().error("OpenAI API key not provided!")
            return

        openai.api_key = api_key
        self.planner = AdaptivePlanner(api_key)

        # Robot state tracking
        self.robot_state = RobotState(
            position=[0.0, 0.0, 0.0],
            orientation=[0.0, 0.0, 0.0, 1.0],
            battery_level=1.0,
            current_task="idle",
            available_actions=[
                "move_to_location", "pick_up_object", "place_object",
                "navigate", "greet_user", "wait", "speak"
            ],
            detected_objects=[],
            environment_map="unknown"
        )

        # Publishers and subscribers
        self.task_command_sub = self.create_subscription(
            String,
            '/task_command',
            self.task_command_callback,
            10
        )

        self.robot_state_sub = self.create_subscription(
            JointState,
            '/joint_states',
            self.joint_state_callback,
            10
        )

        self.plan_pub = self.create_publisher(String, '/task_plan', 10)
        self.execution_status_pub = self.create_publisher(String, '/execution_status', 10)

        # Plan execution
        self.plan_executor = PlanExecutor(self)
        self.current_plan = None

        # Setup timer for plan monitoring
        self.plan_monitor_timer = self.create_timer(1.0, self.monitor_plan_execution)

        self.get_logger().info("LLM Cognitive Planner initialized")

    def task_command_callback(self, msg: String):
        """Handle task commands from higher-level systems"""
        command = msg.data
        self.get_logger().info(f"Received task command: {command}")

        # Generate plan using LLM
        future = asyncio.run(self.planner.generate_context_aware_plan(command))

        if future:
            self.current_plan = future
            self.get_logger().info(f"Generated plan with {len(self.current_plan.steps)} steps")

            # Publish the plan
            plan_msg = String()
            plan_msg.data = json.dumps({
                'task_id': self.current_plan.task_id,
                'description': self.current_plan.description,
                'steps': self.current_plan.steps,
                'status': self.current_plan.status.value
            })
            self.plan_pub.publish(plan_msg)

            # Start execution
            self.execute_current_plan()

    def joint_state_callback(self, msg: JointState):
        """Update robot state from joint states"""
        # Update position based on joint states (simplified)
        # In practice, integrate with localization system
        pass

    def monitor_plan_execution(self):
        """Monitor plan execution and handle unexpected situations"""
        if self.plan_executor.execution_status == TaskStatus.EXECUTING:
            # Check for unexpected situations
            # In practice, this would monitor various sensors and systems
            pass

    async def execute_current_plan(self):
        """Execute the current plan"""
        if self.current_plan:
            self.get_logger().info(f"Starting execution of plan: {self.current_plan.task_id}")

            success = await self.plan_executor.execute_plan(self.current_plan)

            status_msg = String()
            if success:
                status_msg.data = f"Plan completed successfully: {self.current_plan.task_id}"
                self.get_logger().info("Plan executed successfully")
            else:
                status_msg.data = f"Plan execution failed: {self.current_plan.task_id}"
                self.get_logger().error("Plan execution failed")

            self.execution_status_pub.publish(status_msg)

    async def handle_unexpected_situation(self, situation: str):
        """Handle unexpected situations during plan execution"""
        self.get_logger().warn(f"Unexpected situation: {situation}")

        # Assess the situation
        assessment = await self.planner.assess_situation(situation)
        self.get_logger().info(f"Situation assessment: {assessment}")

        # Adapt the plan if needed
        if assessment['recommended_action'] == 'adapt_plan' and self.current_plan:
            adapted_plan = await self.planner.adapt_plan(
                self.current_plan.description,
                situation
            )

            if adapted_plan:
                self.current_plan = adapted_plan
                await self.execute_current_plan()

    # Robot interface methods for plan execution
    async def move_to(self, x: float, y: float, z: float) -> bool:
        """Interface method for moving to a location"""
        # Publish command to navigation system
        self.get_logger().info(f"Moving to location: ({x}, {y}, {z})")
        # In practice, this would call the navigation system
        await asyncio.sleep(2)  # Simulate movement time
        return True

    async def pick_up_object(self, object_name: str, object_id: str) -> bool:
        """Interface method for picking up an object"""
        self.get_logger().info(f"Picking up object: {object_name} (ID: {object_id})")
        # In practice, this would call the manipulation system
        await asyncio.sleep(1)  # Simulate pick-up time
        return True

    async def place_object(self, object_name: str, x: float, y: float, z: float) -> bool:
        """Interface method for placing an object"""
        self.get_logger().info(f"Placing {object_name} at ({x}, {y}, {z})")
        # In practice, this would call the manipulation system
        await asyncio.sleep(1)  # Simulate placement time
        return True

    async def navigate_to(self, destination: str, avoid_obstacles: bool = True) -> bool:
        """Interface method for navigation"""
        self.get_logger().info(f"Navigating to {destination}")
        # In practice, this would call the navigation system
        await asyncio.sleep(3)  # Simulate navigation time
        return True

    async def greet_user(self) -> bool:
        """Interface method for greeting"""
        self.get_logger().info("Greeting user")
        # In practice, this would trigger greeting behavior
        await asyncio.sleep(1)
        return True

    async def speak(self, text: str) -> bool:
        """Interface method for speech"""
        self.get_logger().info(f"Speaking: {text}")
        # In practice, this would call the text-to-speech system
        await asyncio.sleep(0.5)
        return True

def main(args=None):
    rclpy.init(args=args)

    # Run the node in an asyncio event loop
    node = LLMCognitivePlannerNode()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Safety and Ethical Considerations

### Safe Planning Constraints

LLMs must be constrained to ensure safe robot behavior:

```python
class SafeLLMPlanner(AdaptivePlanner):
    def __init__(self, api_key: str):
        super().__init__(api_key)
        self.safety_constraints = self._define_safety_constraints()

    def _define_safety_constraints(self) -> List[str]:
        """Define safety constraints for the LLM"""
        return [
            "Never move toward people at high speed",
            "Maintain safe distance from obstacles",
            "Stop immediately if person is in path",
            "Do not attempt to lift objects beyond weight limit",
            "Avoid stairs and elevated surfaces without proper support",
            "Respect personal space and privacy",
            "Operate within physical capabilities",
            "Prioritize human safety over task completion"
        ]

    def _get_system_prompt(self) -> str:
        """Get safety-aware system prompt"""
        base_prompt = super()._get_system_prompt()

        safety_addition = f"""

        ADDITIONAL SAFETY CONSTRAINTS:
        {chr(10).join(f"- {constraint}" for constraint in self.safety_constraints)}

        Always ensure your plans comply with these safety constraints.
        If a command conflicts with safety, politely explain the issue and suggest alternatives.
        """

        return base_prompt + safety_addition

    def _validate_plan_safety(self, plan: TaskPlan) -> bool:
        """Validate that a plan is safe before execution"""
        for step in plan.steps:
            action = step.get("action")
            params = step.get("parameters", {})

            # Check specific safety rules
            if action == "move_to_location":
                # Verify destination is safe
                x, y, z = params.get("x", 0), params.get("y", 0), params.get("z", 0)
                if not self._is_location_safe(x, y, z):
                    return False

            elif action == "navigate":
                destination = params.get("destination", "")
                if not self._is_navigation_safe(destination):
                    return False

        return True

    def _is_location_safe(self, x: float, y: float, z: float) -> bool:
        """Check if a location is safe for the robot"""
        # In practice, check against map and safety zones
        # This is a simplified check
        return True

    def _is_navigation_safe(self, destination: str) -> bool:
        """Check if navigation to destination is safe"""
        # In practice, check navigation map for safety
        # This is a simplified check
        return True
```

## Performance Optimization

### Efficient LLM Usage

For real-time robotics applications, optimize LLM usage:

```python
import time
from functools import lru_cache

class EfficientLLMPlanner(SafeLLMPlanner):
    def __init__(self, api_key: str, cache_size: int = 128):
        super().__init__(api_key)
        self.response_cache = {}
        self.cache_size = cache_size
        self.last_request_time = 0
        self.min_request_interval = 0.5  # seconds

    @lru_cache(maxsize=128)
    def _cached_plan_generation(self, command_hash: str, prompt: str) -> str:
        """Cache LLM responses for repeated commands"""
        response = openai.ChatCompletion.create(
            model=self.model,
            messages=[
                {"role": "system", "content": self._get_system_prompt()},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=1000
        )
        return response.choices[0].message.content

    async def generate_task_plan(self, natural_language_command: str) -> TaskPlan:
        """Generate task plan with caching and rate limiting"""
        current_time = time.time()

        # Rate limiting
        if current_time - self.last_request_time < self.min_request_interval:
            await asyncio.sleep(self.min_request_interval - (current_time - self.last_request_time))

        # Create command hash for caching
        command_hash = hash(natural_language_command)
        prompt = self._create_planning_prompt(natural_language_command)

        try:
            # Try cached response first
            cached_response = self._cached_plan_generation(command_hash, prompt)

            # Parse and return task plan
            response_obj = type('obj', (object,), {'choices': [{'message': type('msg', (object,), {'content': cached_response})}]})
            task_plan = self._parse_llm_response(response_obj, natural_language_command)

            self.last_request_time = time.time()
            return task_plan

        except Exception as e:
            self.get_logger().error(f"Error in cached planning: {e}")
            # Fall back to regular planning
            return await super().generate_task_plan(natural_language_command)
```

## Troubleshooting Common Issues

### LLM Integration Problems
- Verify API key and rate limits
- Check prompt formatting and structure
- Monitor token usage and costs
- Implement proper error handling

### Planning Issues
- Validate plan safety before execution
- Handle ambiguous commands gracefully
- Implement fallback behaviors
- Monitor execution progress

### Performance Issues
- Optimize prompt length and complexity
- Implement caching for common commands
- Use appropriate model sizes
- Monitor response times

## Summary

LLM cognitive planning enables humanoid robots to understand complex natural language commands and generate sophisticated action sequences. By combining contextual awareness, hierarchical planning, and real-time adaptation, robots can perform complex tasks with human-like reasoning capabilities. The next module will bring together all concepts in a comprehensive capstone project.