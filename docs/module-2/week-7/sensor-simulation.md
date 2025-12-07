---
sidebar_position: 2
---

# Sensor Simulation in Gazebo

## Overview

Sensor simulation is a critical component of robotic simulation environments, particularly for humanoid robots that rely on multiple sensor modalities for perception, navigation, and interaction. Gazebo provides realistic simulation of various sensor types, allowing developers to test perception algorithms, sensor fusion, and control systems in a safe, repeatable environment before deploying to real hardware.

## Types of Sensors in Gazebo

Gazebo supports simulation of numerous sensor types relevant to humanoid robotics:

1. **Camera Sensors** (RGB, depth, stereo)
2. **LiDAR Sensors** (2D and 3D)
3. **IMU Sensors** (Inertial Measurement Units)
4. **Force/Torque Sensors**
5. **Contact Sensors**
6. **GPS Sensors**
7. **Accelerometers and Gyroscopes**

## Camera Sensors

### RGB Camera

An RGB camera simulates a standard visual camera:

```xml
<gazebo reference="camera_link">
  <sensor name="camera" type="camera">
    <update_rate>30</update_rate>
    <camera name="head">
      <horizontal_fov>1.047</horizontal_fov> <!-- 60 degrees -->
      <image>
        <width>640</width>
        <height>480</height>
        <format>R8G8B8</format>
      </image>
      <clip>
        <near>0.1</near>
        <far>100</far>
      </clip>
      <noise>
        <type>gaussian</type>
        <mean>0.0</mean>
        <stddev>0.007</stddev>
      </noise>
    </camera>
    <plugin name="camera_controller" filename="libgazebo_ros_camera.so">
      <robotNamespace>/humanoid_robot</robotNamespace>
      <cameraName>camera</cameraName>
      <imageTopicName>image_raw</imageTopicName>
      <cameraInfoTopicName>camera_info</cameraInfoTopicName>
      <frameName>camera_link</frameName>
      <hackBaseline>0.07</hackBaseline>
      <distortion_k1>0.0</distortion_k1>
      <distortion_k2>0.0</distortion_k2>
      <distortion_k3>0.0</distortion_k3>
      <distortion_t1>0.0</distortion_t1>
      <distortion_t2>0.0</distortion_t2>
    </plugin>
  </sensor>
</gazebo>
```

### Depth Camera

A depth camera provides both RGB and depth information:

```xml
<gazebo reference="depth_camera_link">
  <sensor name="depth_camera" type="depth">
    <update_rate>30</update_rate>
    <camera name="depth">
      <horizontal_fov>1.047</horizontal_fov>
      <image>
        <width>640</width>
        <height>480</height>
        <format>R8G8B8</format>
      </image>
      <clip>
        <near>0.1</near>
        <far>10</far>
      </clip>
    </camera>
    <plugin name="depth_camera_controller" filename="libgazebo_ros_openni_kinect.so">
      <robotNamespace>/humanoid_robot</robotNamespace>
      <cameraName>depth_camera</cameraName>
      <imageTopicName>rgb/image_raw</imageTopicName>
      <depthImageTopicName>depth/image_raw</depthImageTopicName>
      <pointCloudTopicName>depth/points</pointCloudTopicName>
      <cameraInfoTopicName>rgb/camera_info</cameraInfoTopicName>
      <depthImageCameraInfoTopicName>depth/camera_info</depthImageCameraInfoTopicName>
      <frameName>depth_camera_link</frameName>
      <baseline>0.2</baseline>
      <distortion_k1>0.0</distortion_k1>
      <distortion_k2>0.0</distortion_k2>
      <distortion_k3>0.0</distortion_k3>
      <distortion_t1>0.0</distortion_t1>
      <distortion_t2>0.0</distortion_t2>
      <pointCloudCutoff>0.1</pointCloudCutoff>
      <pointCloudCutoffMax>3.0</pointCloudCutoffMax>
      <CxPrime>0</CxPrime>
      <Cx>0</Cx>
      <Cy>0</Cy>
      <focalLength>0</focalLength>
      <hackBaseline>0</hackBaseline>
    </plugin>
  </sensor>
</gazebo>
```

## LiDAR Sensors

### 2D LiDAR (Hokuyo-style)

```xml
<gazebo reference="laser_link">
  <sensor name="laser" type="ray">
    <pose>0 0 0 0 0 0</pose>
    <visualize>true</visualize>
    <update_rate>40</update_rate>
    <ray>
      <scan>
        <horizontal>
          <samples>720</samples>
          <resolution>1</resolution>
          <min_angle>-1.570796</min_angle> <!-- -90 degrees -->
          <max_angle>1.570796</max_angle>   <!-- 90 degrees -->
        </horizontal>
      </scan>
      <range>
        <min>0.10</min>
        <max>30.0</max>
        <resolution>0.01</resolution>
      </range>
    </ray>
    <plugin name="laser_controller" filename="libgazebo_ros_laser.so">
      <robotNamespace>/humanoid_robot</robotNamespace>
      <topicName>scan</topicName>
      <frameName>laser_link</frameName>
    </plugin>
  </sensor>
</gazebo>
```

### 3D LiDAR (Velodyne-style)

```xml
<gazebo reference="velodyne_link">
  <sensor name="velodyne" type="ray">
    <pose>0 0 0 0 0 0</pose>
    <visualize>false</visualize>
    <update_rate>10</update_rate>
    <ray>
      <scan>
        <horizontal>
          <samples>1800</samples>
          <resolution>1</resolution>
          <min_angle>-3.14159265359</min_angle> <!-- -π -->
          <max_angle>3.14159265359</max_angle>  <!-- π -->
        </horizontal>
        <vertical>
          <samples>32</samples>
          <resolution>1</resolution>
          <min_angle>-0.436332</min_angle> <!-- -25 degrees -->
          <max_angle>0.279253</max_angle>  <!-- 16 degrees -->
        </vertical>
      </scan>
      <range>
        <min>0.2</min>
        <max>100</max>
        <resolution>0.001</resolution>
      </range>
    </ray>
    <plugin name="velodyne_controller" filename="libgazebo_ros_velodyne_gpu.so">
      <robotNamespace>/humanoid_robot</robotNamespace>
      <topicName>velodyne_points</topicName>
      <frameName>velodyne_link</frameName>
      <min_range>0.9</min_range>
      <max_range>130</max_range>
      <gaussian_noise>0.008</gaussian_noise>
    </plugin>
  </sensor>
</gazebo>
```

## IMU Sensors

IMU sensors provide acceleration, angular velocity, and orientation data:

```xml
<gazebo reference="imu_link">
  <sensor name="imu_sensor" type="imu">
    <always_on>true</always_on>
    <update_rate>100</update_rate>
    <visualize>false</visualize>
    <imu>
      <angular_velocity>
        <x>
          <noise type="gaussian">
            <mean>0.0</mean>
            <stddev>2e-4</stddev>
            <bias_mean>0.0000075</bias_mean>
            <bias_stddev>0.0000008</bias_stddev>
          </noise>
        </x>
        <y>
          <noise type="gaussian">
            <mean>0.0</mean>
            <stddev>2e-4</stddev>
            <bias_mean>0.0000075</bias_mean>
            <bias_stddev>0.0000008</bias_stddev>
          </noise>
        </y>
        <z>
          <noise type="gaussian">
            <mean>0.0</mean>
            <stddev>2e-4</stddev>
            <bias_mean>0.0000075</bias_mean>
            <bias_stddev>0.0000008</bias_stddev>
          </noise>
        </z>
      </angular_velocity>
      <linear_acceleration>
        <x>
          <noise type="gaussian">
            <mean>0.0</mean>
            <stddev>1.7e-2</stddev>
            <bias_mean>0.1</bias_mean>
            <bias_stddev>0.001</bias_stddev>
          </noise>
        </x>
        <y>
          <noise type="gaussian">
            <mean>0.0</mean>
            <stddev>1.7e-2</stddev>
            <bias_mean>0.1</bias_mean>
            <bias_stddev>0.001</bias_stddev>
          </noise>
        </y>
        <z>
          <noise type="gaussian">
            <mean>0.0</mean>
            <stddev>1.7e-2</stddev>
            <bias_mean>0.1</bias_mean>
            <bias_stddev>0.001</bias_stddev>
          </noise>
        </z>
      </linear_acceleration>
    </imu>
    <plugin name="imu_plugin" filename="libgazebo_ros_imu.so">
      <robotNamespace>/humanoid_robot</robotNamespace>
      <topicName>imu</topicName>
      <serviceName>imu_service</serviceName>
      <gaussianNoise>0.0</gaussianNoise>
      <updateRate>100.0</updateRate>
      <bodyName>imu_link</bodyName>
      <frameName>imu_link</frameName>
      <initialOrientationAsReference>false</initialOrientationAsReference>
      <orientationEnabled>true</orientationEnabled>
    </plugin>
  </sensor>
</gazebo>
```

## Force/Torque Sensors

Force/torque sensors are crucial for humanoid robots to understand interaction forces:

```xml
<gazebo reference="left_foot">
  <sensor name="left_foot_ft_sensor" type="force_torque">
    <always_on>true</always_on>
    <update_rate>100</update_rate>
    <force_torque>
      <frame>child</frame>
      <measure_direction>child_to_parent</measure_direction>
    </force_torque>
    <plugin name="left_foot_ft_plugin" filename="libgazebo_ros_ft_sensor.so">
      <robotNamespace>/humanoid_robot</robotNamespace>
      <topicName>left_foot/ft_sensor</topicName>
      <jointName>left_ankle</jointName>
    </plugin>
  </sensor>
</gazebo>
```

## Contact Sensors

Contact sensors detect when parts of the robot make contact with the environment:

```xml
<gazebo reference="left_foot">
  <collision name="left_foot_collision">
    <surface>
      <contact>
        <ode>
          <soft_cfm>0</soft_cfm>
          <soft_erp>0.2</soft_erp>
          <kp>1e+13</kp>
          <kd>1</kd>
          <max_vel>100</max_vel>
          <min_depth>0.001</min_depth>
        </ode>
      </contact>
    </surface>
  </collision>
  <sensor name="left_foot_contact_sensor" type="contact">
    <always_on>true</always_on>
    <update_rate>100</update_rate>
    <contact>
      <collision>left_foot_collision</collision>
    </contact>
    <plugin name="left_foot_contact_plugin" filename="libgazebo_ros_bumper.so">
      <robotNamespace>/humanoid_robot</robotNamespace>
      <topicName>left_foot_contact</topicName>
      <bumperTopicName>left_foot_bumper</bumperTopicName>
    </plugin>
  </sensor>
</gazebo>
```

## Sensor Fusion in Simulation

### Combining Multiple Sensors

For humanoid robots, sensor fusion is essential for robust perception:

```python
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, LaserScan, Imu, PointCloud2
from geometry_msgs.msg import PoseStamped
from tf2_ros import TransformListener, Buffer
import tf2_geometry_msgs
import numpy as np
from scipy.spatial.transform import Rotation as R

class SensorFusionNode(Node):
    def __init__(self):
        super().__init__('sensor_fusion_node')

        # Initialize sensor data storage
        self.camera_data = None
        self.laser_data = None
        self.imu_data = None

        # Initialize TF buffer and listener
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

        # Create subscribers for different sensors
        self.camera_sub = self.create_subscription(
            Image, '/humanoid_robot/camera/image_raw', self.camera_callback, 10)
        self.laser_sub = self.create_subscription(
            LaserScan, '/humanoid_robot/scan', self.laser_callback, 10)
        self.imu_sub = self.create_subscription(
            Imu, '/humanoid_robot/imu', self.imu_callback, 10)

        # Publisher for fused perception data
        self.perception_pub = self.create_publisher(PoseStamped, '/perception/pose', 10)

        # Timer for fusion processing
        self.fusion_timer = self.create_timer(0.1, self.fusion_callback)

    def camera_callback(self, msg):
        # Process camera data
        self.camera_data = msg
        self.get_logger().info(f"Received camera data: {msg.width}x{msg.height}")

    def laser_callback(self, msg):
        # Process laser data
        self.laser_data = msg
        self.get_logger().info(f"Received laser data: {len(msg.ranges)} ranges")

    def imu_callback(self, msg):
        # Process IMU data
        self.imu_data = msg
        self.get_logger().info("Received IMU data")

    def fusion_callback(self):
        # Perform sensor fusion
        if self.camera_data and self.laser_data and self.imu_data:
            # Example: Combine IMU orientation with position from other sources
            pose = PoseStamped()
            pose.header.stamp = self.get_clock().now().to_msg()
            pose.header.frame_id = "map"

            # Use IMU for orientation
            pose.pose.orientation = self.imu_data.orientation

            # For position, you might combine data from multiple sources
            # This is a simplified example
            pose.pose.position.x = 0.0  # Placeholder
            pose.pose.position.y = 0.0  # Placeholder
            pose.pose.position.z = 0.0  # Placeholder

            # Publish fused perception
            self.perception_pub.publish(pose)

def main(args=None):
    rclpy.init(args=args)
    fusion_node = SensorFusionNode()

    try:
        rclpy.spin(fusion_node)
    except KeyboardInterrupt:
        pass
    finally:
        fusion_node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Sensor Calibration and Noise Models

### Adding Realistic Noise

Realistic noise models are important for training robust perception algorithms:

```xml
<sensor name="realistic_camera" type="camera">
  <camera name="head">
    <noise>
      <type>gaussian</type>
      <mean>0.0</mean>
      <stddev>0.007</stddev>
    </noise>
  </camera>
</sensor>

<sensor name="realistic_lidar" type="ray">
  <ray>
    <range>
      <noise type="gaussian">
        <mean>0.0</mean>
        <stddev>0.01</stddev>
        <bias_mean>0.0</bias_mean>
        <bias_stddev>0.0</bias_stddev>
      </noise>
    </range>
  </ray>
</sensor>
```

## Practical Exercise: Multi-Sensor Humanoid Perception

Create a simulation environment with your humanoid robot equipped with:

1. A camera on the head for visual perception
2. A 2D LiDAR on the torso for obstacle detection
3. IMUs in multiple locations for balance and orientation
4. Force/torque sensors in the feet for balance control

Write a ROS node that:
- Subscribes to all sensor streams
- Implements a simple object detection algorithm using camera data
- Uses LiDAR data for obstacle avoidance
- Combines IMU data for balance control
- Publishes commands to keep the robot stable

## Sensor Placement for Humanoid Robots

### Head-Mounted Sensors
- RGB-D cameras for visual perception
- Microphones for voice interaction
- Inertial sensors for head orientation

### Torso-Mounted Sensors
- 2D/3D LiDAR for environment mapping
- GPS for outdoor localization (if applicable)
- Additional IMUs for torso orientation

### Limb-Mounted Sensors
- Force/torque sensors in joints for interaction
- Tactile sensors in hands for manipulation
- Contact sensors in feet for balance

## Performance Considerations

### 1. Update Rates
- Higher update rates provide more responsive perception but consume more CPU
- Balance update rates based on sensor requirements and available computational resources

### 2. Sensor Complexity
- Complex sensors (3D LiDAR, high-resolution cameras) consume more computational resources
- Consider the trade-off between sensor fidelity and simulation performance

### 3. Noise Models
- Realistic noise models improve training quality but may slow down simulation
- Use appropriate noise levels for your specific application

## Troubleshooting Common Issues

### 1. Sensor Data Not Publishing
- Check that sensor plugins are properly loaded
- Verify topic names and namespaces
- Ensure the physics engine is running

### 2. Incorrect Sensor Data
- Verify sensor placement in the URDF
- Check coordinate frame transformations
- Validate sensor parameters and noise models

### 3. Performance Issues
- Reduce sensor update rates
- Simplify sensor models
- Adjust physics parameters

## Integration with ROS Ecosystem

### Message Types
- Use standard ROS message types (sensor_msgs, geometry_msgs)
- Ensure proper timestamping and frame IDs
- Implement proper coordinate frame transformations

### Sensor Drivers
- Use existing Gazebo plugins when possible
- Write custom plugins for specialized sensors
- Ensure proper integration with ROS control frameworks

## Summary

Sensor simulation in Gazebo is essential for developing robust humanoid robots that can perceive and interact with their environment. By properly configuring and combining multiple sensor types, you can create realistic simulation environments that prepare your robot for real-world deployment. The next module will cover NVIDIA Isaac for advanced AI-powered perception and navigation.