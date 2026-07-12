import rclpy
from rclpy.node import Node

from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster

import math


class TFBroadcaster(Node):

    def __init__(self):
        super().__init__('tf_broadcaster')

        self.br = TransformBroadcaster(self)

        self.timer = self.create_timer(0.1, self.broadcast_tf)

        self.angle = 0.0

    def broadcast_tf(self):

        t = TransformStamped()

        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = "base_link"
        t.child_frame_id = "camera_link"

        t.transform.translation.x = 0.0
        t.transform.translation.y = 0.0
        t.transform.translation.z = 1.0

        self.angle += 0.05

        t.transform.rotation.x = 0.0
        t.transform.rotation.y = 0.0
        t.transform.rotation.z = math.sin(self.angle / 2)
        t.transform.rotation.w = math.cos(self.angle / 2)

        self.br.sendTransform(t)


def main(args=None):
    rclpy.init(args=args)

    node = TFBroadcaster()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
