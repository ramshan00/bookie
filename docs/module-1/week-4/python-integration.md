---
sidebar_position: 2
---

# Python Integration with rclpy

## Overview

The `rclpy` package is the Python client library for ROS 2. It provides Python bindings for the ROS 2 client library infrastructure (rcl), allowing you to write ROS 2 nodes in Python. This module will cover how to effectively use rclpy to create robust and efficient robotic applications.

## Understanding rclpy

`rclpy` is part of the ROS 2 Python ecosystem and provides a Python API that closely mirrors the underlying C API. It allows you to create nodes, publishers, subscribers, services, and clients in Python, making it easier to prototype and develop robotic applications.

### Key Components of rclpy

1. **Nodes**: The basic execution unit in ROS 2
2. **Publishers**: Send messages to topics
3. **Subscribers**: Receive messages from topics
4. **Services**: Handle request/response interactions
5. **Clients**: Make requests to services
6. **Actions**: Handle long-running tasks with feedback

## Creating Your First rclpy Node

Let's start by creating a simple node that publishes messages:

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalPublisher(Node):

    def __init__(self):
        super().__init__('minimal_publisher')
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = f'Hello World: {self.i}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.i += 1

def main(args=None):
    rclpy.init(args=args)
    minimal_publisher = MinimalPublisher()

    try:
        rclpy.spin(minimal_publisher)
    except KeyboardInterrupt:
        pass
    finally:
        minimal_publisher.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Publishers and Subscribers

### Publisher Example

```python
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
import math

class LaserPublisher(Node):

    def __init__(self):
        super().__init__('laser_publisher')
        self.publisher_ = self.create_publisher(LaserScan, 'scan', 10)
        self.timer = self.create_timer(0.1, self.publish_scan)

    def publish_scan(self):
        msg = LaserScan()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'laser_frame'

        # Configure laser scan parameters
        msg.angle_min = -math.pi / 2
        msg.angle_max = math.pi / 2
        msg.angle_increment = math.pi / 180  # 1 degree
        msg.time_increment = 0.0
        msg.scan_time = 0.1
        msg.range_min = 0.1
        msg.range_max = 10.0

        # Generate sample ranges
        num_readings = int((msg.angle_max - msg.angle_min) / msg.angle_increment) + 1
        msg.ranges = [2.0 + 0.1 * i for i in range(num_readings)]
        msg.intensities = [100.0 for _ in range(num_readings)]

        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    laser_publisher = LaserPublisher()

    try:
        rclpy.spin(laser_publisher)
    except KeyboardInterrupt:
        pass
    finally:
        laser_publisher.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Subscriber Example

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalSubscriber(Node):

    def __init__(self):
        super().__init__('minimal_subscriber')
        self.subscription = self.create_subscription(
            String,
            'topic',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        self.get_logger().info(f'I heard: "{msg.data}"')

def main(args=None):
    rclpy.init(args=args)
    minimal_subscriber = MinimalSubscriber()

    try:
        rclpy.spin(minimal_subscriber)
    except KeyboardInterrupt:
        pass
    finally:
        minimal_subscriber.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Services and Clients

### Service Server

```python
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class MinimalService(Node):

    def __init__(self):
        super().__init__('minimal_service')
        self.srv = self.create_service(AddTwoInts, 'add_two_ints', self.add_two_ints_callback)

    def add_two_ints_callback(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info(f'Returning {request.a} + {request.b} = {response.sum}')
        return response

def main(args=None):
    rclpy.init(args=args)
    minimal_service = MinimalService()

    try:
        rclpy.spin(minimal_service)
    except KeyboardInterrupt:
        pass
    finally:
        minimal_service.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Service Client

```python
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class MinimalClient(Node):

    def __init__(self):
        super().__init__('minimal_client')
        self.cli = self.create_client(AddTwoInts, 'add_two_ints')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Service not available, waiting again...')
        self.req = AddTwoInts.Request()

    def send_request(self, a, b):
        self.req.a = a
        self.req.b = b
        self.future = self.cli.call_async(self.req)
        rclpy.spin_until_future_complete(self, self.future)
        return self.future.result()

def main(args=None):
    rclpy.init(args=args)
    minimal_client = MinimalClient()
    response = minimal_client.send_request(1, 2)
    minimal_client.get_logger().info(f'Result of add_two_ints: {response.sum}')
    minimal_client.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Advanced rclpy Features

### Using Callback Groups

Callback groups allow you to control the threading model used to execute callbacks:

```python
import rclpy
from rclpy.node import Node
from rclpy.callback_groups import MutuallyExclusiveCallbackGroup
from rclpy.executors import MultiThreadedExecutor
import threading

class AdvancedNode(Node):

    def __init__(self):
        super().__init__('advanced_node')

        # Create a callback group
        cb_group = MutuallyExclusiveCallbackGroup()

        # Create timers with the callback group
        self.timer1 = self.create_timer(1.0, self.timer1_callback, callback_group=cb_group)
        self.timer2 = self.create_timer(2.0, self.timer2_callback, callback_group=cb_group)

    def timer1_callback(self):
        self.get_logger().info(f'Timer 1 callback executed in thread {threading.current_thread().name}')

    def timer2_callback(self):
        self.get_logger().info(f'Timer 2 callback executed in thread {threading.current_thread().name}')

def main(args=None):
    rclpy.init(args=args)
    node = AdvancedNode()

    # Use MultiThreadedExecutor to handle multiple callbacks
    executor = MultiThreadedExecutor(num_threads=4)
    executor.add_node(node)

    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Parameter Handling

```python
import rclpy
from rclpy.node import Node

class ParameterNode(Node):

    def __init__(self):
        super().__init__('parameter_node')

        # Declare parameters with default values
        self.declare_parameter('robot_name', 'my_robot')
        self.declare_parameter('max_velocity', 1.0)
        self.declare_parameter('safety_distance', 0.5)

        # Get parameter values
        self.robot_name = self.get_parameter('robot_name').value
        self.max_velocity = self.get_parameter('max_velocity').value
        self.safety_distance = self.get_parameter('safety_distance').value

        self.get_logger().info(f'Robot: {self.robot_name}, Max Vel: {self.max_velocity}')

def main(args=None):
    rclpy.init(args=args)
    node = ParameterNode()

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

## Best Practices

### 1. Resource Management
Always properly clean up resources in a try/finally block or use context managers when possible.

### 2. Exception Handling
Handle potential exceptions, especially during network operations or hardware interactions.

### 3. Logging
Use the built-in logger for debugging and monitoring rather than print statements.

### 4. Threading Considerations
Be aware of the threading model and use appropriate callback groups for thread safety.

## Practical Exercise

Create a Python node that:
1. Subscribes to a topic called "sensor_data" that publishes Float64 messages
2. Maintains a running average of the last 10 sensor values
3. Publishes the average to a topic called "sensor_average"
4. Implements a service that returns the current average when called

This exercise will help you practice combining publishers, subscribers, and services in a single node.

## Summary

In this module, we've covered the essential aspects of using rclpy for Python-based ROS 2 development. We've explored publishers, subscribers, services, and advanced features like callback groups and parameters. These tools form the foundation for creating sophisticated robotic applications in Python.