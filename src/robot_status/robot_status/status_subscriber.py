import rclpy
from rclpy.node import Node

from robot_interfaces.msg import RobotStatus


class StatusSubscriber(Node):

    def __init__(self):
        super().__init__('status_subscriber')

        self.subscription = self.create_subscription(
            RobotStatus,
            'robot_status',
            self.callback,
            10
        )

    def callback(self, msg):
        self.get_logger().info(
            f"""
Robot Name      : {msg.robot_name}
Battery Level   : {msg.battery_level} %
Temperature     : {msg.temperature} °C
Emergency Stop  : {msg.emergency_stop}
"""
        )


def main(args=None):
    rclpy.init(args=args)

    node = StatusSubscriber()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
