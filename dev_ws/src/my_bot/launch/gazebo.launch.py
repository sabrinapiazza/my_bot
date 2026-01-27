import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import ExecuteProcess, TimerAction
from launch.substitutions import Command
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue

def generate_launch_description():

    pkg_my_bot = get_package_share_directory('my_bot')

    # File paths
    urdf_file = os.path.join(pkg_my_bot, 'description', 'robot.urdf.xacro')
    world_file = os.path.join(pkg_my_bot, 'worlds', 'garden.sdf')
    bridge_config = os.path.join(pkg_my_bot, 'config', 'gz_bridge.yaml')

    # Process xacro - wrap in ParameterValue
    robot_description_content = ParameterValue(
        Command(['xacro ', urdf_file]),
        value_type=str
    )

    return LaunchDescription([
        
        # Launch Gazebo in HEADLESS mode (no GUI)
        ExecuteProcess(
            cmd=['gz', 'sim', '-r', '-s', world_file],
            output='screen'
        ),

        # Robot State Publisher
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            output='screen',
            parameters=[{
                'robot_description': robot_description_content,
                'use_sim_time': True
            }]
        ),

        # Wait 5 seconds then spawn robot
        TimerAction(
            period=5.0,
            actions=[
                Node(
                    package='ros_gz_sim',
                    executable='create',
                    arguments=[
                        '-topic', 'robot_description',
                        '-name', 'garden_rover',
                        '-x', '0.0',
                        '-y', '0.0',
                        '-z', '0.2'
                    ],
                    output='screen'
                )
            ]
        ),

        # Gazebo-ROS Bridge
        Node(
            package='ros_gz_bridge',
            executable='parameter_bridge',
            parameters=[{'config_file': bridge_config}],
            output='screen'
        ),

    ])