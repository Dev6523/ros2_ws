from setuptools import find_packages, setup

package_name = 'robot_action'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(),
    data_files=[
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name]
        ),
        (
            'share/' + package_name,
            ['package.xml']
        ),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='dev',
    maintainer_email='your-divakarchaturvedi236@gmail.com',
    description='ROS2 Action package',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'action_server = robot_action.action_server:main',
            'action_client = robot_action.action_client:main',
        ],
    },
)
