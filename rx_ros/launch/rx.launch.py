from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    use_simulation = LaunchConfiguration('use_simulation')
    num_gloves = LaunchConfiguration('num_gloves')
    use_fastcom = LaunchConfiguration('use_fastcom')
    use_Rx_Pro = LaunchConfiguration('use_Rx_Pro')

    launch_main_node = Node(
        package='rx_ros',
        executable='rx_manager',
        name='rx_manager',
        parameters=[{
            'num_gloves': num_gloves,
            'use_simulation': use_simulation,
            'use_fastcom': use_fastcom,
            'use_Rx_Pro': use_Rx_Pro,
        }],
        output='screen',
    )
    return LaunchDescription([
        DeclareLaunchArgument('num_gloves', default_value='1'),
        DeclareLaunchArgument('use_simulation', default_value='false'),
        DeclareLaunchArgument('use_fastcom', default_value='false'),
        DeclareLaunchArgument('use_Rx_Pro', default_value='false'),
        launch_main_node
    ])