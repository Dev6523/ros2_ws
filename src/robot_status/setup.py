from setuptools import find_packages, setup

package_name = 'robot_status'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name],
        ),
        (
            'share/' + package_name,
            ['package.xml'],
        ),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='dev',
    maintainer_email='your-divakarchaturvedi236@gmail.com',
    description='Robot status publisher and subscriber',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'status_publisher = robot_status.status_publisher:main',
            'status_subscriber = robot_status.status_subscriber:main',
        ],
    },
)
