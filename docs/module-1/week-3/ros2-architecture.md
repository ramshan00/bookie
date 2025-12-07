---
sidebar_position: 1
---

# ROS 2 Architecture: The Foundation of Modern Robotics

## Overview

Robot Operating System 2 (ROS 2) is a flexible framework for writing robot software. It's a collection of tools, libraries, and conventions that aim to simplify the task of creating complex and robust robot behavior across a wide variety of robot platforms.

Unlike traditional software frameworks, ROS 2 is not a runtime environment but a middleware that provides services designed for a heterogeneous computer cluster. This means ROS 2 can handle communication between processes running on the same system, different systems on a network, or even between different types of systems.

## Key Concepts

### Nodes
A node is an executable that uses ROS 2 to communicate with other nodes. Nodes are designed to be used as modular building blocks of a ROS 2 system. A single system may have many nodes running at once, each handling different aspects of the robot's functionality.

```python
import rclpy
from rclpy.node import Node

class MinimalPublisher(Node):

    def __init__(self):
        super().__init__('minimal_publisher')
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = 'Hello World: %d' % self.i
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.i += 1
```

### Topics and Messages
Topics are named buses over which nodes exchange messages. Each topic has a type, which is defined by a message specification. Nodes can publish messages to a topic or subscribe to messages from a topic.

### Services
Services provide a request/reply communication pattern. A service client sends a request message to a service server, which then performs some task and returns a response message.

### Actions
Actions are like services, but they are designed for long-running tasks. They provide feedback during execution and can be canceled.

## ROS 2 Architecture Components

### DDS (Data Distribution Service)
ROS 2 uses DDS as its underlying communication layer. DDS provides reliable, real-time data exchange between nodes. Different DDS implementations (Fast DDS, Cyclone DDS, RTI Connext) can be used with ROS 2.

### RMW (ROS Middleware) Layer
The ROS Middleware layer abstracts the underlying DDS implementation, allowing ROS 2 to work with different DDS vendors.

### Launch System
The launch system provides a way to start multiple nodes with a single command, along with configuration parameters.

## Practical Exercise

Create a simple ROS 2 package with a publisher and subscriber:

1. Create a new workspace:
```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws
```

2. Create a package:
```bash
cd src
ros2 pkg create --build-type ament_python my_robot_pkg
```

3. Implement the publisher and subscriber nodes as shown in the example above.

4. Build and run your package:
```bash
cd ~/ros2_ws
colcon build --packages-select my_robot_pkg
source install/setup.bash
ros2 run my_robot_pkg minimal_publisher
```

## Summary

ROS 2 provides a robust architecture for developing complex robotic systems. Its modular design allows for scalable and maintainable robot applications. Understanding these core concepts is essential for building humanoid robots that can effectively communicate between different subsystems.

In the next section, we'll explore how to integrate Python with ROS 2 using the rclpy library.