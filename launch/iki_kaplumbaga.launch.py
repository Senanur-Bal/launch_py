import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition, UnlessCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    pkg_share = get_package_share_directory('launch_py')
    default_yaml = os.path.join(pkg_share, 'config', 'iki_kaplumbaga.yaml')

    hiz1_arg = DeclareLaunchArgument(
        'hiz1',
        default_value='1.2',
        description='kt1 icin dogrusal hiz (linear_x)',
    )
    hiz2_arg = DeclareLaunchArgument(
        'hiz2',
        default_value='2.2',
        description='kt2 icin dogrusal hiz (linear_x)',
    )
    use_yaml_arg = DeclareLaunchArgument(
        'use_yaml',
        default_value='false',
        description='Bonus: true yapilirsa parametreler YAML dosyasindan okunur',
    )
    params_file_arg = DeclareLaunchArgument(
        'params_file',
        default_value=default_yaml,
        description='YAML parametre dosyasinin yolu',
    )

    hiz1 = LaunchConfiguration('hiz1')
    hiz2 = LaunchConfiguration('hiz2')
    use_yaml = LaunchConfiguration('use_yaml')
    params_file = LaunchConfiguration('params_file')

    sim1 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt1',
        name='sim',
        output='screen',
    )
    sim2 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt2',
        name='sim',
        output='screen',
    )

    hareket1_cli = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt1',
        name='daire_param_1',
        parameters=[{'linear_x': hiz1, 'angular_z': 0.8}],
        condition=UnlessCondition(use_yaml),
        output='screen',
    )
    hareket2_cli = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt2',
        name='daire_param_2',
        parameters=[{'linear_x': hiz2, 'angular_z': 1.4}],
        condition=UnlessCondition(use_yaml),
        output='screen',
    )

    hareket1_yaml = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt1',
        name='daire_param_1',
        parameters=[params_file],
        condition=IfCondition(use_yaml),
        output='screen',
    )
    hareket2_yaml = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt2',
        name='daire_param_2',
        parameters=[params_file],
        condition=IfCondition(use_yaml),
        output='screen',
    )

    return LaunchDescription([
        hiz1_arg,
        hiz2_arg,
        use_yaml_arg,
        params_file_arg,
        sim1,
        sim2,
        hareket1_cli,
        hareket2_cli,
        hareket1_yaml,
        hareket2_yaml,
    ])
