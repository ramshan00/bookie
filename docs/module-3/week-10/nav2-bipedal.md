---
sidebar_position: 3
---

# Nav2 for Bipedal Movement

## Overview

Navigation 2 (Nav2) is the navigation stack for ROS 2, providing path planning, trajectory execution, and obstacle avoidance capabilities. For humanoid robots, Nav2 requires specialized adaptation to handle the unique challenges of bipedal locomotion, including balance maintenance, footstep planning, and dynamic stability. This module covers how to configure and customize Nav2 for bipedal humanoid robots.

## Challenges of Bipedal Navigation

Bipedal navigation presents unique challenges compared to wheeled or tracked robots:

1. **Balance Requirements**: Maintaining stability during movement
2. **Footstep Planning**: Precise placement of feet for stable locomotion
3. **Dynamic Stability**: Handling the inherently unstable nature of bipedal gait
4. **Terrain Adaptation**: Adapting to uneven surfaces and obstacles
5. **Limited Turning Radius**: Constraints on how the robot can maneuver

## Nav2 Architecture Overview

Nav2 consists of several key components that work together:

1. **Map Server**: Provides static and costmap representations
2. **Local Planner**: Generates velocity commands for immediate movement
3. **Global Planner**: Creates high-level path plans
4. **Controller Server**: Manages the execution of navigation tasks
5. **Behavior Tree**: Orchestrates navigation behaviors
6. **Lifecycle Manager**: Manages component states

## Nav2 Configuration for Humanoid Robots

### Basic Configuration File

```yaml
# nav2_params_humanoid.yaml
amcl:
  ros__parameters:
    use_sim_time: true
    alpha1: 0.2
    alpha2: 0.2
    alpha3: 0.2
    alpha4: 0.2
    alpha5: 0.2
    base_frame_id: "base_link"
    beam_skip_distance: 0.5
    beam_skip_error_threshold: 0.9
    beam_skip_threshold: 0.3
    do_beamskip: false
    global_frame_id: "map"
    lambda_short: 0.1
    laser_likelihood_max_dist: 2.0
    laser_max_range: 100.0
    laser_min_range: -1.0
    laser_model_type: "likelihood_field"
    max_beams: 60
    max_particles: 2000
    min_particles: 500
    odom_frame_id: "odom"
    pf_err: 0.05
    pf_z: 0.99
    recovery_alpha_fast: 0.0
    recovery_alpha_slow: 0.0
    resample_interval: 1
    robot_model_type: "nav2_amcl::DifferentialMotionModel"
    save_pose_rate: 0.5
    sigma_hit: 0.2
    tf_broadcast: true
    transform_tolerance: 1.0
    update_min_a: 0.2
    update_min_d: 0.25
    z_hit: 0.5
    z_max: 0.05
    z_rand: 0.5
    z_short: 0.05

amcl_map_client:
  ros__parameters:
    use_sim_time: true

amcl_rclcpp_node:
  ros__parameters:
    use_sim_time: true

bt_navigator:
  ros__parameters:
    use_sim_time: true
    global_frame: map
    robot_base_frame: base_link
    odom_topic: /odom
    default_bt_xml_filename: "navigate_w_replanning_and_recovery.xml"
    plugin_lib_names:
    - nav2_compute_path_to_pose_action_bt_node
    - nav2_follow_path_action_bt_node
    - nav2_back_up_action_bt_node
    - nav2_spin_action_bt_node
    - nav2_wait_action_bt_node
    - nav2_clear_costmap_service_bt_node
    - nav2_is_stuck_condition_bt_node
    - nav2_goal_reached_condition_bt_node
    - nav2_goal_updated_condition_bt_node
    - nav2_initial_pose_received_condition_bt_node
    - nav2_reinitialize_global_localization_service_bt_node
    - nav2_rate_controller_bt_node
    - nav2_distance_controller_bt_node
    - nav2_speed_controller_bt_node
    - nav2_truncate_path_action_bt_node
    - nav2_goal_updater_node_bt_node
    - nav2_recovery_node_bt_node
    - nav2_pipeline_sequence_bt_node
    - nav2_round_robin_node_bt_node
    - nav2_transform_available_condition_bt_node
    - nav2_time_expired_condition_bt_node
    - nav2_path_expiring_timer_condition
    - nav2_distance_traveled_condition_bt_node
    - nav2_single_trigger_bt_node
    - nav2_is_battery_low_condition_bt_node
    - nav2_navigate_through_poses_action_bt_node
    - nav2_navigate_to_pose_action_bt_node
    - nav2_remove_passed_goals_action_bt_node
    - nav2_planner_selector_bt_node
    - nav2_controller_selector_bt_node
    - nav2_goal_checker_selector_bt_node
    - nav2_controller_cancel_bt_node
    - nav2_path_longer_on_approach_bt_node
    - nav2_wait_cancel_bt_node
    - nav2_spin_cancel_bt_node
    - nav2_back_up_cancel_bt_node

bt_navigator_rclcpp_node:
  ros__parameters:
    use_sim_time: true

controller_server:
  ros__parameters:
    use_sim_time: true
    controller_frequency: 20.0
    min_x_velocity_threshold: 0.001
    min_y_velocity_threshold: 0.5
    min_theta_velocity_threshold: 0.001
    progress_checker_plugin: "progress_checker"
    goal_checker_plugin: "goal_checker"
    controller_plugins: ["FollowPath"]

    # Humanoid-specific controller
    FollowPath:
      plugin: "nav2_mppi_controller::MPPIController"
      time_steps: 50
      model_dt: 0.05
      batch_size: 1000
      vx_std: 0.2
      vy_std: 0.2
      wz_std: 0.3
      vx_max: 0.4
      vx_min: -0.2
      vy_max: 0.2
      wz_max: 0.9
      costmap_weight: 1.0
      reference_cost_weight: 1.0
      obstacle_cost_weight: 5.0
      goal_cost_weight: 3.0
      goal_angle_weight: 2.0
      xy_goal_tolerance: 0.25
      yaw_goal_tolerance: 0.25
      simulation_time: 2.0
      speed_scaling_factor: 0.2
      no_overshoot: True

controller_server_rclcpp_node:
  ros__parameters:
    use_sim_time: true

local_costmap:
  local_costmap:
    ros__parameters:
      update_frequency: 5.0
      publish_frequency: 2.0
      global_frame: odom
      robot_base_frame: base_link
      use_sim_time: true
      rolling_window: true
      width: 6
      height: 6
      resolution: 0.05
      robot_radius: 0.3  # Humanoid-specific radius
      plugins: ["voxel_layer", "inflation_layer"]
      inflation_layer:
        plugin: "nav2_costmap_2d::InflationLayer"
        cost_scaling_factor: 3.0
        inflation_radius: 0.55
      voxel_layer:
        plugin: "nav2_costmap_2d::VoxelLayer"
        enabled: True
        publish_voxel_map: True
        origin_z: 0.0
        z_resolution: 0.2
        z_voxels: 10
        max_obstacle_height: 2.0
        mark_threshold: 0
        observation_sources: scan
        scan:
          topic: /scan
          max_obstacle_height: 2.0
          clearing: True
          marking: True
          data_type: "LaserScan"
          raytrace_max_range: 3.0
          raytrace_min_range: 0.0
          obstacle_max_range: 2.5
          obstacle_min_range: 0.0
  local_costmap_client:
    ros__parameters:
      use_sim_time: true
  local_costmap_rclcpp_node:
    ros__parameters:
      use_sim_time: true

global_costmap:
  global_costmap:
    ros__parameters:
      update_frequency: 1.0
      publish_frequency: 1.0
      global_frame: map
      robot_base_frame: base_link
      use_sim_time: true
      robot_radius: 0.3  # Humanoid-specific radius
      resolution: 0.05
      track_unknown_space: false
      plugins: ["static_layer", "obstacle_layer", "inflation_layer"]
      obstacle_layer:
        plugin: "nav2_costmap_2d::ObstacleLayer"
        enabled: True
        observation_sources: scan
        scan:
          topic: /scan
          max_obstacle_height: 2.0
          clearing: True
          marking: True
          data_type: "LaserScan"
          raytrace_max_range: 3.0
          raytrace_min_range: 0.0
          obstacle_max_range: 2.5
          obstacle_min_range: 0.0
      static_layer:
        plugin: "nav2_costmap_2d::StaticLayer"
        map_subscribe_transient_local: True
      inflation_layer:
        plugin: "nav2_costmap_2d::InflationLayer"
        cost_scaling_factor: 3.0
        inflation_radius: 0.55
  global_costmap_client:
    ros__parameters:
      use_sim_time: true
  global_costmap_rclcpp_node:
    ros__parameters:
      use_sim_time: true

planner_server:
  ros__parameters:
    expected_planner_frequency: 20.0
    use_sim_time: true
    planner_plugins: ["GridBased"]
    GridBased:
      plugin: "nav2_navfn_planner::NavfnPlanner"
      tolerance: 0.5
      use_astar: false
      allow_unknown: true

planner_server_rclclcpp_node:
  ros__parameters:
    use_sim_time: true

recoveries_server:
  ros__parameters:
    costmap_topic: local_costmap/costmap_raw
    footprint_topic: local_costmap/published_footprint
    cycle_frequency: 10.0
    recovery_plugins: ["spin", "backup", "wait"]
    recovery_plugin_types: ["nav2_recoveries::Spin", "nav2_recoveries::BackUp", "nav2_recoveries::Wait"]
    spin:
      plugin: "nav2_recoveries::Spin"
      ideal_linear_velocity: 0.0
      ideal_angular_velocity: 0.4
      commanded_linear_velocity: 0.0
      commanded_angular_velocity: 0.1
      min_duration: 5.0
      max_duration: 15.0
    backup:
      plugin: "nav2_recoveries::BackUp"
      sim_granularity: 0.02
      backup_vel: -0.05
      backup_dist: 0.15
      sim_time: 2.0
    wait:
      plugin: "nav2_recoveries::Wait"
      sim_time: 2.0
      wait_duration: 5.0

robot_state_publisher:
  ros__parameters:
    use_sim_time: true

waypoint_follower:
  ros__parameters:
    loop_rate: 20
    stop_on_failure: false
    waypoint_task_executor_plugin: "wait_at_waypoint"
    wait_at_waypoint:
      plugin: "nav2_waypoint_follower::WaitAtWaypoint"
      enabled: true
      waypoint_pause_duration: 200
```

## Bipedal-Specific Navigation Considerations

### Footstep Planning

For humanoid robots, traditional velocity-based navigation must be adapted to footstep-based navigation:

```python
# Example footstep planner for humanoid navigation
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Pose, Point
from nav_msgs.msg import Path
from std_msgs.msg import Float64MultiArray
import numpy as np

class FootstepPlanner(Node):
    def __init__(self):
        super().__init__('footstep_planner')

        # Subscribe to global path from Nav2
        self.path_sub = self.create_subscription(
            Path,
            '/plan',
            self.path_callback,
            10
        )

        # Publish footstep commands
        self.footstep_pub = self.create_publisher(
            Float64MultiArray,
            '/footstep_commands',
            10
        )

        # Humanoid-specific parameters
        self.step_length = 0.3  # 30cm step length
        self.step_width = 0.2   # 20cm step width (side-to-side)
        self.step_height = 0.05 # 5cm step height for clearance
        self.com_height = 0.8   # Center of mass height

    def path_callback(self, msg):
        # Convert global path to footstep sequence
        footstep_sequence = self.plan_footsteps(msg.poses)

        # Publish footstep commands
        cmd_msg = Float64MultiArray()
        cmd_msg.data = footstep_sequence
        self.footstep_pub.publish(cmd_msg)

    def plan_footsteps(self, path_poses):
        """Convert continuous path to discrete footsteps"""
        footsteps = []

        # Start with current robot position
        current_pos = path_poses[0].pose.position
        left_foot = [current_pos.x, current_pos.y + self.step_width/2, current_pos.z]
        right_foot = [current_pos.x, current_pos.y - self.step_width/2, current_pos.z]

        # Alternate feet for walking
        use_left = True

        for i in range(1, len(path_poses)):
            target_pos = path_poses[i].pose.position

            # Calculate next step position based on path direction
            if use_left:
                # Move left foot toward target
                next_left = self.calculate_next_foot_position(left_foot, target_pos, right_foot)
                footsteps.append(['left', next_left[0], next_left[1], next_left[2]])
                left_foot = next_left
            else:
                # Move right foot toward target
                next_right = self.calculate_next_foot_position(right_foot, target_pos, left_foot)
                footsteps.append(['right', next_right[0], next_right[1], next_right[2]])
                right_foot = next_right

            use_left = not use_left

        return self.convert_footsteps_to_commands(footsteps)

    def calculate_next_foot_position(self, current_foot, target_pos, other_foot):
        """Calculate next foot position based on target and other foot position"""
        # Calculate direction vector to target
        dx = target_pos.x - current_foot[0]
        dy = target_pos.y - current_foot[1]

        # Normalize and scale to step length
        dist = np.sqrt(dx*dx + dy*dy)
        if dist > 0:
            dx = dx * self.step_length / dist
            dy = dy * self.step_length / dist

        # Calculate new foot position
        new_x = current_foot[0] + dx
        new_y = current_foot[1] + dy
        new_z = current_foot[2] + self.step_height  # Add step height for clearance

        return [new_x, new_y, new_z]

    def convert_footsteps_to_commands(self, footsteps):
        """Convert footstep sequence to joint command format"""
        commands = []

        for footstep in footsteps:
            foot_type, x, y, z = footstep
            # Convert to joint space commands (simplified)
            # In practice, use inverse kinematics to calculate joint angles
            joint_angles = self.inverse_kinematics(x, y, z, foot_type)
            commands.extend(joint_angles)

        return commands

    def inverse_kinematics(self, x, y, z, foot_type):
        """Calculate joint angles for desired foot position"""
        # Simplified inverse kinematics
        # In practice, implement full leg IK for your specific humanoid
        return [0.0] * 6  # Placeholder for 6 DOF leg
```

### Balance Maintenance During Navigation

```python
# Balance controller for humanoid navigation
class BalanceController(Node):
    def __init__(self):
        super().__init__('balance_controller')

        # Subscribe to robot state
        self.imu_sub = self.create_subscription(
            Imu,
            '/imu',
            self.imu_callback,
            10
        )

        self.joint_state_sub = self.create_subscription(
            JointState,
            '/joint_states',
            self.joint_state_callback,
            10
        )

        # Publish balance correction commands
        self.balance_cmd_pub = self.create_publisher(
            Float64MultiArray,
            '/balance_commands',
            10
        )

        # Balance control parameters
        self.com_reference = 0.8  # Desired CoM height
        self.max_tilt = 0.1       # Maximum acceptable tilt (radians)

    def imu_callback(self, msg):
        # Extract orientation and angular velocity
        orientation = msg.orientation
        angular_velocity = msg.angular_velocity

        # Calculate balance error
        roll, pitch, yaw = self.quaternion_to_euler(orientation)

        # Check if robot is tilting too much
        if abs(pitch) > self.max_tilt or abs(roll) > self.max_tilt:
            # Generate balance correction
            correction = self.calculate_balance_correction(roll, pitch, angular_velocity)
            self.publish_balance_correction(correction)

    def calculate_balance_correction(self, roll, pitch, angular_vel):
        """Calculate balance correction commands"""
        # PID-like balance controller
        kp = 10.0  # Proportional gain
        kd = 2.0   # Derivative gain

        # Calculate correction based on tilt and angular velocity
        correction_roll = -kp * roll - kd * angular_vel.x
        correction_pitch = -kp * pitch - kd * angular_vel.y

        return [correction_roll, correction_pitch]

    def quaternion_to_euler(self, q):
        """Convert quaternion to Euler angles"""
        import math
        sinr_cosp = 2 * (q.w * q.x + q.y * q.z)
        cosr_cosp = 1 - 2 * (q.x * q.x + q.y * q.y)
        roll = math.atan2(sinr_cosp, cosr_cosp)

        sinp = 2 * (q.w * q.y - q.z * q.x)
        pitch = math.asin(sinp)

        siny_cosp = 2 * (q.w * q.z + q.x * q.y)
        cosy_cosp = 1 - 2 * (q.y * q.y + q.z * q.z)
        yaw = math.atan2(siny_cosp, cosy_cosp)

        return roll, pitch, yaw
```

## Humanoid-Specific Navigation Controllers

### MPPI Controller Configuration for Humanoid

The Model Predictive Path Integral (MPPI) controller is well-suited for humanoid navigation:

```yaml
controller_server:
  ros__parameters:
    use_sim_time: true
    controller_frequency: 10.0  # Lower frequency for humanoid stability
    min_x_velocity_threshold: 0.001
    min_y_velocity_threshold: 0.001
    min_theta_velocity_threshold: 0.001
    progress_checker_plugin: "progress_checker"
    goal_checker_plugin: "goal_checker"
    controller_plugins: ["HumanoidMPPIController"]

    HumanoidMPPIController:
      plugin: "nav2_mppi_controller::MPPIController"
      time_steps: 30              # Reduced for humanoid stability
      model_dt: 0.1               # Longer time steps for stability
      batch_size: 500             # Smaller batch for real-time
      vx_std: 0.1                 # Reduced for stability
      vy_std: 0.1
      wz_std: 0.2
      vx_max: 0.2                 # Slower max speed for humanoid
      vx_min: -0.1
      vy_max: 0.1
      wz_max: 0.5                 # Reduced angular velocity
      costmap_weight: 2.0         # Higher obstacle avoidance
      reference_cost_weight: 1.0
      obstacle_cost_weight: 8.0   # Stronger obstacle avoidance
      goal_cost_weight: 3.0
      goal_angle_weight: 1.0      # Reduced to prioritize stability
      xy_goal_tolerance: 0.3      # Larger tolerance for humanoid
      yaw_goal_tolerance: 0.3
      simulation_time: 3.0        # Longer prediction horizon
      speed_scaling_factor: 0.1   # Conservative speed scaling
      no_overshoot: True
```

### Footstep-Based Local Planner

```python
# Custom local planner for humanoid footstep navigation
from nav2_core.local_planner import LocalPlanner
from geometry_msgs.msg import PoseStamped, Twist
from nav_msgs.msg import Path
from sensor_msgs.msg import LaserScan
import numpy as np

class HumanoidFootstepPlanner(LocalPlanner):
    def __init__(self):
        self.initialized = False
        self.current_goal = None
        self.footstep_generator = FootstepGenerator()
        self.balance_controller = BalanceController()

    def configure(self, tf_buffer, costmap_ros, local_plan_topic, global_frame,
                  robot_base_frame, transform_tolerance):
        """Configure the local planner"""
        self.tf_buffer = tf_buffer
        self.costmap_ros = costmap_ros
        self.local_plan_topic = local_plan_topic
        self.global_frame = global_frame
        self.robot_base_frame = robot_base_frame
        self.transform_tolerance = transform_tolerance
        self.initialized = True

    def activate(self):
        """Activate the local planner"""
        pass

    def deactivate(self):
        """Deactivate the local planner"""
        pass

    def cleanup(self):
        """Clean up the local planner"""
        self.initialized = False

    def setPlan(self, path):
        """Set the global plan"""
        self.global_plan = path

    def computeVelocityCommands(self, pose, velocity, goal_checker):
        """Compute velocity commands for humanoid navigation"""
        if not self.initialized:
            return Twist()

        # Generate footstep plan instead of velocity commands
        footstep_plan = self.footstep_generator.generate_footsteps(
            pose, self.global_plan
        )

        # Check if footsteps are safe (no obstacles)
        if self.are_footsteps_safe(footstep_plan):
            # Convert footsteps to balance-maintaining commands
            twist_cmd = self.convert_footsteps_to_velocity(footstep_plan)
            return twist_cmd
        else:
            # Stop and replan if footsteps are unsafe
            stop_cmd = Twist()
            return stop_cmd

    def are_footsteps_safe(self, footstep_plan):
        """Check if planned footsteps are safe from obstacles"""
        # Use costmap to check if footstep locations are traversable
        costmap = self.costmap_ros.getCostmap()

        for footstep in footstep_plan:
            x, y = footstep.position.x, footstep.position.y
            map_x, map_y = costmap.worldToMap(x, y)

            if costmap.getCost(map_x, map_y) >= 253:  # lethal obstacle
                return False

        return True

    def convert_footsteps_to_velocity(self, footstep_plan):
        """Convert footstep plan to velocity commands"""
        if not footstep_plan:
            return Twist()

        # Calculate desired velocity based on first few footsteps
        first_step = footstep_plan[0]

        # Calculate direction and distance to first step
        dx = first_step.position.x - 0  # current position assumed to be 0,0
        dy = first_step.position.y - 0

        # Convert to velocity commands
        twist = Twist()
        twist.linear.x = min(0.2, np.sqrt(dx*dx + dy*dy) * 2)  # Scale to reasonable speed
        twist.angular.z = np.arctan2(dy, dx) * 0.5  # Scale angular velocity

        return twist
```

## Behavior Trees for Humanoid Navigation

Custom behavior trees can handle humanoid-specific navigation behaviors:

```xml
<!-- humanoid_navigate_w_replanning_and_recovery.xml -->
<root main_tree_to_execute="MainTree">
    <BehaviorTree ID="MainTree">
        <PipelineSequence name="NavigateWithReplanning">
            <RateController hz="1.0">
                <ComputePathToPose goal="{goal}" path="{path}" planner_id="GridBased"/>
            </RateController>
            <RecoveryNode number_of_retries="6">
                <PipelineSequence name="ClearingControl">
                    <ClearEntireCostmap name="ClearLocalCostmap" service_name="local_costmap/clear_entirely_local_costmap"/>
                    <ClearEntireCostmap name="ClearGlobalCostmap" service_name="global_costmap/clear_entirely_global_costmap"/>
                </PipelineSequence>
                <PipelineSequence name="FollowPathControl">
                    <FollowPath path="{path}" controller_id="FollowPath"/>
                </PipelineSequence>
            </RecoveryNode>
            <ReactiveFallback name="RecoveryFallback">
                <GoalUpdated/>
                <PipelineSequence name="RecoveryActions">
                    <RoundRobin name="RecoveryActions">
                        <Spin spin_dist="1.57"/>
                        <Wait wait_duration="5"/>
                    </RoundRobin>
                </PipelineSequence>
            </ReactiveFallback>
        </PipelineSequence>
    </BehaviorTree>
</root>
```

## Integration with Isaac ROS

### Isaac ROS Navigation Components

Isaac ROS provides specialized navigation components that can enhance humanoid navigation:

```python
# Integration with Isaac ROS navigation
class IsaacHumanoidNavigator(Node):
    def __init__(self):
        super().__init__('isaac_humanoid_navigator')

        # Isaac ROS specific components
        self.leg_odometry_sub = self.create_subscription(
            Odometry,
            '/isaac_leg_odometry',
            self.leg_odometry_callback,
            10
        )

        self.foot_contact_sub = self.create_subscription(
            ContactState,
            '/left_foot_contact',
            self.foot_contact_callback,
            10
        )

        self.foot_contact_sub2 = self.create_subscription(
            ContactState,
            '/right_foot_contact',
            self.foot_contact_callback2,
            10
        )

        # Enhanced navigation with Isaac ROS
        self.setup_isaac_navigation()

    def leg_odometry_callback(self, msg):
        # Use Isaac ROS leg odometry for more accurate pose estimation
        # during bipedal locomotion
        pass

    def foot_contact_callback(self, msg):
        # Monitor foot contact for balance and navigation state
        if msg.contacts:
            self.left_foot_in_contact = True
        else:
            self.left_foot_in_contact = False

    def setup_isaac_navigation(self):
        # Configure Isaac ROS enhanced navigation features
        self.get_logger().info('Setting up Isaac ROS enhanced navigation')
```

## Practical Exercise: Implementing Bipedal Navigation

Create a complete bipedal navigation system that:

1. Takes a global path from Nav2
2. Converts it to footstep plans
3. Maintains balance during navigation
4. Handles dynamic obstacles
5. Integrates with humanoid control systems

```python
# Complete humanoid navigation system
import rclpy
from rclpy.node import Node
from nav2_msgs.action import NavigateToPose
from geometry_msgs.msg import PoseStamped, Twist
from sensor_msgs.msg import LaserScan, Imu
from std_msgs.msg import Float64MultiArray
from action_msgs.msg import GoalStatus
import math
import numpy as np

class HumanoidNavigationSystem(Node):
    def __init__(self):
        super().__init__('humanoid_navigation_system')

        # Navigation state
        self.navigation_active = False
        self.current_goal = None
        self.footstep_planner = FootstepPlanner()
        self.balance_controller = BalanceController()

        # Action client for Nav2
        self.nav_client = ActionClient(
            self,
            NavigateToPose,
            'navigate_to_pose'
        )

        # Subscribers
        self.imu_sub = self.create_subscription(Imu, '/imu', self.imu_callback, 10)
        self.scan_sub = self.create_subscription(LaserScan, '/scan', self.scan_callback, 10)

        # Publishers
        self.cmd_vel_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.footstep_pub = self.create_publisher(Float64MultiArray, '/footstep_commands', 10)

        # Navigation parameters
        self.safety_distance = 0.5  # meters
        self.max_step_size = 0.3    # meters

    def navigate_to_pose(self, x, y, theta):
        """Initiate navigation to specified pose"""
        goal_msg = NavigateToPose.Goal()
        goal_msg.pose.header.frame_id = 'map'
        goal_msg.pose.header.stamp = self.get_clock().now().to_msg()
        goal_msg.pose.pose.position.x = x
        goal_msg.pose.pose.position.y = y
        goal_msg.pose.pose.orientation.z = math.sin(theta / 2.0)
        goal_msg.pose.pose.orientation.w = math.cos(theta / 2.0)

        self.nav_client.wait_for_server()
        future = self.nav_client.send_goal_async(
            goal_msg,
            feedback_callback=self.navigation_feedback
        )

        future.add_done_callback(self.goal_response_callback)
        self.navigation_active = True
        self.current_goal = (x, y, theta)

    def navigation_feedback(self, feedback_msg):
        """Handle navigation feedback"""
        remaining = feedback_msg.feedback.distance_remaining
        self.get_logger().info(f'Distance to goal: {remaining:.2f}m')

    def imu_callback(self, msg):
        """Monitor robot balance during navigation"""
        if self.navigation_active:
            # Check balance and adjust navigation if needed
            roll, pitch, _ = self.quaternion_to_euler(msg.orientation)

            if abs(pitch) > 0.2 or abs(roll) > 0.2:
                # Robot is losing balance, slow down or stop
                self.emergency_stop()

    def scan_callback(self, msg):
        """Check for obstacles during navigation"""
        if self.navigation_active:
            # Check if path is clear
            min_distance = min([r for r in msg.ranges if not math.isnan(r)])

            if min_distance < self.safety_distance:
                # Obstacle detected, handle accordingly
                self.handle_obstacle(min_distance)

    def handle_obstacle(self, min_distance):
        """Handle obstacle detection during navigation"""
        self.get_logger().warn(f'Obstacle detected at {min_distance:.2f}m')

        # Stop current navigation
        stop_cmd = Twist()
        self.cmd_vel_pub.publish(stop_cmd)

        # Plan alternative route if possible
        # In practice, this would trigger Nav2 to replan

    def emergency_stop(self):
        """Emergency stop for balance recovery"""
        self.get_logger().error('Balance threshold exceeded - emergency stop!')

        # Publish stop command
        stop_cmd = Twist()
        self.cmd_vel_pub.publish(stop_cmd)

        # Reset navigation state
        self.navigation_active = False

    def quaternion_to_euler(self, q):
        """Convert quaternion to Euler angles"""
        import math
        sinr_cosp = 2 * (q.w * q.x + q.y * q.z)
        cosr_cosp = 1 - 2 * (q.x * q.x + q.y * q.y)
        roll = math.atan2(sinr_cosp, cosr_cosp)

        sinp = 2 * (q.w * q.y - q.z * q.x)
        pitch = math.asin(sinp)

        siny_cosp = 2 * (q.w * q.z + q.x * q.y)
        cosy_cosp = 1 - 2 * (q.y * q.y + q.z * q.z)
        yaw = math.atan2(siny_cosp, cosy_cosp)

        return roll, pitch, yaw

def main(args=None):
    rclpy.init(args=args)
    nav_system = HumanoidNavigationSystem()

    # Example: Navigate to a goal
    nav_system.navigate_to_pose(3.0, 2.0, 0.0)

    try:
        rclpy.spin(nav_system)
    except KeyboardInterrupt:
        pass
    finally:
        nav_system.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Performance Optimization for Humanoid Navigation

### Computational Efficiency

Humanoid navigation requires careful optimization due to balance constraints:

```yaml
# Optimized parameters for humanoid navigation
controller_server:
  ros__parameters:
    controller_frequency: 10.0    # Lower for stability
    max_iterations: 5             # Limit computation per cycle
    oscillation_timeout: 0.0      # Disable for humanoid
    oscillation_distance: 0.0     # Disable for humanoid

local_costmap:
  local_costmap:
    ros__parameters:
      update_frequency: 2.0       # Lower update rate
      publish_frequency: 1.0      # Lower publish rate
      width: 4                    # Smaller local map
      height: 4
```

### Safety and Recovery Behaviors

```yaml
recoveries_server:
  ros__parameters:
    recovery_plugins: ["balance_recovery", "backup", "wait"]
    recovery_plugin_types: ["HumanoidBalanceRecovery", "nav2_recoveries::BackUp", "nav2_recoveries::Wait"]
    balance_recovery:
      plugin: "HumanoidBalanceRecovery"
      max_tilt_angle: 0.3
      recovery_time: 5.0
    backup:
      plugin: "nav2_recoveries::BackUp"
      sim_granularity: 0.05       # Larger steps for efficiency
      backup_vel: -0.05
      backup_dist: 0.2
      sim_time: 3.0
```

## Troubleshooting Common Issues

### Navigation Instability
- Verify footstep planning parameters
- Check balance controller tuning
- Validate sensor fusion
- Ensure proper CoM estimation

### Path Following Issues
- Adjust controller parameters for humanoid dynamics
- Verify footstep-to-velocity conversion
- Check localization accuracy
- Validate map quality

### Performance Problems
- Reduce computational complexity
- Optimize sensor update rates
- Simplify costmap resolution
- Adjust prediction horizon

## Summary

Nav2 for bipedal movement requires significant adaptation from traditional navigation approaches to account for the unique challenges of humanoid locomotion. By combining footstep planning, balance maintenance, and traditional navigation concepts, humanoid robots can achieve stable and effective navigation. The next modules will cover voice interaction and cognitive planning for complete autonomous humanoid operation.