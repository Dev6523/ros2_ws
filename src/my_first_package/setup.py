from setuptools import find_packages, setup

package_name = 'my_first_package'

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
    (
        'share/' + package_name + '/launch',
        ['launch/robot_launch.py']
    ),
],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='dev',
    maintainer_email='your-divakarchaturvedi236@gmail.com',
    description='My first ROS 2 package',
    license='TODO',

    entry_points={
        'console_scripts': [
            'my_node = my_first_package.my_node:main',
            'publisher_node = my_first_package.publisher_node:main',
            'subscriber_node = my_first_package.subscriber_node:main',
        ],
    },
)
