---
sidebar_position: 1
---

# Physics Simulation in Gazebo

## Overview

Gazebo is a powerful 3D simulation environment that provides accurate physics simulation, high-quality graphics, and convenient programmatic interfaces. For humanoid robotics, Gazebo serves as the primary digital twin environment where robots can be tested safely before deployment on real hardware. This module covers the fundamentals of physics simulation in Gazebo and how to create realistic humanoid robot simulations.

## Gazebo Architecture

Gazebo consists of several key components:

1. **Physics Engine**: Handles collision detection and response
2. **Rendering Engine**: Provides visual rendering
3. **Sensor System**: Simulates various sensor types
4. **Communication Interface**: Uses transport layer for inter-process communication

### Supported Physics Engines

Gazebo supports multiple physics engines:
- **ODE (Open Dynamics Engine)**: Default engine, good for most applications
- **Bullet**: Good for complex collision detection
- **Simbody**: Advanced multi-body dynamics
- **DART**: Dynamic Animation and Robotics Toolkit

## Setting Up a Gazebo Environment

### Basic World File

A Gazebo world file is an SDF (Simulation Description Format) file that defines the environment:

```xml
<?xml version="1.0" ?>
<sdf version="1.7">
  <world name="default">
    <!-- Include the default outdoor environment -->
    <include>
      <uri>model://ground_plane</uri>
    </include>

    <include>
      <uri>model://sun</uri>
    </include>

    <!-- Add your robot here -->
    <include>
      <uri>model://humanoid_robot</uri>
      <pose>0 0 1 0 0 0</pose>
    </include>

    <!-- Add obstacles -->
    <model name="box">
      <pose>-2 0 0.5 0 0 0</pose>
      <link name="link">
        <collision name="collision">
          <geometry>
            <box>
              <size>1 1 1</size>
            </box>
          </geometry>
        </collision>
        <visual name="visual">
          <geometry>
            <box>
              <size>1 1 1</size>
            </box>
          </geometry>
        </visual>
        <inertial>
          <mass>1.0</mass>
          <inertia>
            <ixx>0.166667</ixx>
            <ixy>0</ixy>
            <ixz>0</ixz>
            <iyy>0.166667</iyy>
            <iyz>0</iyz>
            <izz>0.166667</izz>
          </inertia>
        </inertial>
      </link>
    </model>
  </world>
</sdf>
```

## Physics Properties in Gazebo

### Material Properties

Materials in Gazebo define how objects interact physically:

```xml
<material name="rubber">
  <pbr>
    <metal>
      <albedo_map>file://materials/textures/rubber.png</albedo_map>
    </metal>
  </pbr>
</material>
```

### Collision Properties

Collision properties define how objects interact when they come into contact:

```xml
<collision name="collision">
  <geometry>
    <box>
      <size>0.1 0.1 0.1</size>
    </box>
  </geometry>
  <surface>
    <friction>
      <ode>
        <mu>1.0</mu>
        <mu2>1.0</mu2>
      </ode>
    </friction>
    <bounce>
      <restitution_coefficient>0.1</restitution_coefficient>
      <threshold>100000</threshold>
    </bounce>
    <contact>
      <ode>
        <soft_cfm>0</soft_cfm>
        <soft_erp>0.2</soft_erp>
        <kp>1e+13</kp>
        <kd>1</kd>
        <max_vel>0.01</max_vel>
        <min_depth>0</min_depth>
      </ode>
    </contact>
  </surface>
</collision>
```

## Integrating Humanoid Robots with Gazebo

### Adding Gazebo Plugins to URDF

To make your humanoid robot work in Gazebo, you need to add Gazebo-specific plugins to your URDF:

```xml
<!-- Add Gazebo plugins to your URDF -->
<gazebo>
  <plugin name="gazebo_ros_control" filename="libgazebo_ros_control.so">
    <robotNamespace>/humanoid_robot</robotNamespace>
  </plugin>
</gazebo>

<!-- For each link, you can add visual properties -->
<gazebo reference="base_link">
  <material>Gazebo/Blue</material>
  <turnGravityOff>false</turnGravityOff>
</gazebo>

<gazebo reference="head">
  <material>Gazebo/White</material>
</gazebo>
```

### Joint Control Plugins

For controlling humanoid joints in simulation:

```xml
<gazebo>
  <plugin name="joint_state_publisher" filename="libgazebo_ros_joint_state_publisher.so">
    <joint_name>neck_joint</joint_name>
    <joint_name>left_shoulder_pitch</joint_name>
    <joint_name>left_elbow</joint_name>
    <!-- Add other joint names -->
  </plugin>
</gazebo>

<gazebo>
  <plugin name="position_controllers" filename="libgazebo_ros_joint_position.so">
    <robotNamespace>/humanoid_robot</robotNamespace>
    <robotParam>robot_description</robotParam>
    <commandTopic>position_commands</commandTopic>
    <stateTopic>joint_states</stateTopic>
    <jointName>left_shoulder_pitch</jointName>
    <serviceName>position_service</serviceName>
  </plugin>
</gazebo>
```

## Advanced Physics Simulation

### Contact Sensors

For detecting when parts of your humanoid robot make contact:

```xml
<gazebo reference="left_foot">
  <sensor name="left_foot_contact" type="contact">
    <always_on>1</always_on>
    <update_rate>30</update_rate>
    <contact>
      <collision>left_foot_collision</collision>
    </contact>
    <plugin name="left_foot_contact_plugin" filename="libgazebo_ros_bumper.so">
      <robotNamespace>/humanoid_robot</robotNamespace>
      <topicName>left_foot_bumper</topicName>
    </plugin>
  </sensor>
</gazebo>
```

### Force/Torque Sensors

For measuring forces and torques at joints:

```xml
<gazebo reference="left_knee">
  <sensor name="left_knee_ft" type="force_torque">
    <always_on>true</always_on>
    <update_rate>100</update_rate>
    <force_torque>
      <frame>child</frame>
      <measure_direction>child_to_parent</measure_direction>
    </force_torque>
  </sensor>
</gazebo>
```

## Simulation Parameters and Tuning

### Physics Engine Parameters

```xml
<physics name="default_physics" type="ode">
  <max_step_size>0.001</max_step_size>
  <real_time_factor>1</real_time_factor>
  <real_time_update_rate>1000</real_time_update_rate>
  <gravity>0 0 -9.8</gravity>
  <ode>
    <solver>
      <type>quick</type>
      <iters>10</iters>
      <sor>1.0</sor>
    </solver>
    <constraints>
      <cfm>0</cfm>
      <erp>0.2</erp>
      <contact_max_correcting_vel>100</contact_max_correcting_vel>
      <contact_surface_layer>0.001</contact_surface_layer>
    </constraints>
  </ode>
</physics>
```

### Real-time Performance

For humanoid robots, real-time performance is crucial. Consider these parameters:

- **Max step size**: Smaller values (0.001) for more accurate simulation but slower performance
- **Real-time factor**: Set to 1.0 for real-time simulation
- **Update rates**: Higher rates for more responsive control but higher CPU usage

## Running Gazebo with ROS

### Launch File Example

```xml
<launch>
  <!-- Load robot description -->
  <param name="robot_description" command="$(find xacro)/xacro.py '$(find humanoid_description)/urdf/humanoid.xacro'" />

  <!-- Start Gazebo -->
  <include file="$(find gazebo_ros)/launch/empty_world.launch">
    <arg name="world_name" value="$(find humanoid_gazebo)/worlds/humanoid_world.world"/>
    <arg name="paused" value="false"/>
    <arg name="use_sim_time" value="true"/>
    <arg name="gui" value="true"/>
    <arg name="headless" value="false"/>
    <arg name="debug" value="false"/>
  </include>

  <!-- Spawn robot in Gazebo -->
  <node name="spawn_urdf" pkg="gazebo_ros" type="spawn_model"
        args="-param robot_description -urdf -model humanoid_robot -x 0 -y 0 -z 1" />

  <!-- Start robot state publisher -->
  <node name="robot_state_publisher" pkg="robot_state_publisher" type="robot_state_publisher" />
</launch>
```

## Practical Exercise: Humanoid Walking Simulation

Create a simple walking pattern for your humanoid robot:

1. Create a Gazebo world with a flat ground plane
2. Add your humanoid robot model to the world
3. Write a ROS node that sends joint commands to make the robot take steps
4. Use contact sensors on the feet to detect when the robot is stable
5. Implement a simple walking gait pattern

```python
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray
import math
import time

class SimpleWalker(Node):
    def __init__(self):
        super().__init__('simple_walker')

        # Joint command publisher
        self.joint_pub = self.create_publisher(Float64MultiArray, '/joint_commands', 10)

        # Create a timer for the walking pattern
        self.timer = self.create_timer(0.01, self.walk_callback)
        self.time = 0.0

        # Walking parameters
        self.step_height = 0.1
        self.step_length = 0.2
        self.walk_freq = 0.5  # steps per second

    def walk_callback(self):
        msg = Float64MultiArray()

        # Simple walking gait - alternate legs
        left_leg_pos = self.step_length * math.sin(2 * math.pi * self.walk_freq * self.time)
        right_leg_pos = self.step_length * math.sin(2 * math.pi * self.walk_freq * self.time + math.pi)

        # Add some hip movement for balance
        left_hip = 0.1 * math.sin(2 * math.pi * self.walk_freq * self.time)
        right_hip = 0.1 * math.sin(2 * math.pi * self.walk_freq * self.time + math.pi)

        # Knee bend for stepping motion
        left_knee = self.step_height * abs(math.sin(2 * math.pi * self.walk_freq * self.time))
        right_knee = self.step_height * abs(math.sin(2 * math.pi * self.walk_freq * self.time + math.pi))

        # Assemble joint positions (this would need to match your robot's joint order)
        joint_positions = [
            left_leg_pos,  # left hip
            left_knee,     # left knee
            right_leg_pos, # right hip
            right_knee,    # right knee
            0.0,           # left arm (balance)
            0.0            # right arm (balance)
        ]

        msg.data = joint_positions
        self.joint_pub.publish(msg)

        self.time += 0.01

def main(args=None):
    rclpy.init(args=args)
    walker = SimpleWalker()

    try:
        rclpy.spin(walker)
    except KeyboardInterrupt:
        pass
    finally:
        walker.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Performance Optimization

### 1. Simplify Collision Models
Use simple geometric shapes for collision detection instead of complex meshes.

### 2. Adjust Physics Parameters
- Use appropriate step sizes for your simulation needs
- Balance accuracy with performance

### 3. Limit Update Rates
Don't update sensors at unnecessarily high frequencies.

### 4. Use Efficient World Models
Avoid overly complex environments that slow down simulation.

## Troubleshooting Common Issues

### 1. Robot Falls Through Ground
- Check that collision elements are properly defined
- Verify inertial properties are reasonable
- Adjust physics engine parameters

### 2. Jittery Movement
- Increase physics update rate
- Adjust constraint parameters
- Check joint limits and effort values

### 3. Performance Issues
- Simplify collision models
- Reduce world complexity
- Adjust real-time factor

## Summary

Physics simulation in Gazebo provides the foundation for testing humanoid robots in a safe, controlled environment. Understanding how to configure physics properties, integrate with ROS, and optimize performance is crucial for effective robot development. The next module will cover sensor simulation, which is essential for creating realistic perception systems for humanoid robots.