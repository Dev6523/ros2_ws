from setuptools import find_packages, setup

package_name = 'robot_service'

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
    description='ROS2 service package',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'add_server = robot_service.add_server:main',
            'add_client = robot_service.add_client:main',
        ],
    },
)
