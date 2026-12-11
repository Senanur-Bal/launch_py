from geometry_msgs.msg import Twist
import rclpy
from rclpy.node import Node


class DaireParam(Node):

    def __init__(self):
        super().__init__('daire_param')
        self.declare_parameter('linear_x', 1.0)
        self.declare_parameter('angular_z', 0.5)
        self.pub = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)
        self.create_timer(0.1, self.tick)

    def tick(self):
        msg = Twist()
        msg.linear.x = float(self.get_parameter('linear_x').value)
        msg.angular.z = float(self.get_parameter('angular_z').value)
        self.pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = DaireParam()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
