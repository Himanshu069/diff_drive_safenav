import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    pkg = get_package_share_directory('diff_drive_safenav')
    nav2_params = os.path.join(pkg, 'config', 'nav2_mppi.yaml')

    return LaunchDescription([
        DeclareLaunchArgument('use_sim_time', default_value='True'),

        Node(
            package='nav2_planner',
            executable='planner_server',
            name='planner_server',
            output='screen',
            parameters=[nav2_params, {'use_sim_time': LaunchConfiguration('use_sim_time')}],
        ),
        Node(
            package='nav2_controller',
            executable='controller_server',
            name='controller_server',
            output='screen',
            parameters=[nav2_params, {'use_sim_time': LaunchConfiguration('use_sim_time')}],
            remappings=[('cmd_vel', 'cmd_vel')],
        ),
        Node(
            package='nav2_bt_navigator',
            executable='bt_navigator',
            name='bt_navigator',
            output='screen',
            parameters=[nav2_params, {'use_sim_time': LaunchConfiguration('use_sim_time')}],
        ),
        Node(
            package='nav2_waypoint_follower',
            executable='waypoint_follower',
            name='waypoint_follower',
            output='screen',
            parameters=[nav2_params, {'use_sim_time': LaunchConfiguration('use_sim_time')}],
        ),
        Node(
            package='nav2_lifecycle_manager',
            executable='lifecycle_manager',
            name='lifecycle_manager_navigation',
            output='screen',
            parameters=[
                {'use_sim_time': LaunchConfiguration('use_sim_time')},
                {'autostart': True},
                {'node_names': [
                    'planner_server',
                    'controller_server',
                    'bt_navigator',
                    'waypoint_follower',
                ]},
            ],
        ),
    ])
