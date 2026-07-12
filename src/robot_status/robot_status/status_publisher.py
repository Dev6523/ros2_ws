import rclpy
from rclpy.node import Node

from robot_interfaces.msg import RobotStatus


class StatusPublisher(Node):

    def __init__(self):
        super().__init__('status_publisher')

        self.publisher = self.create_publisher(
            RobotStatus,
            'robot_status',
            10
        )

        self.timer = self.create_timer(
            2.0,
            self.publish_status
        )

    def publish_status(self):
        msg = RobotStatus()

        msg.robot_name = "RoboOne"
        msg.battery_level = 88.5
        msg.temperature = 34.2
        msg.emergency_stop = False

        self.publisher.publish(msg)

        self.get_logger().info(
            f"Published: {msg.robot_name}, "
            f"Battery={msg.battery_level}, "
            f"Temperature={msg.temperature}, "
            f"Emergency={msg.emergency_stop}"
        )


def main(args=None):
    rclpy.init(args=args)

    node = StatusPublisher()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
