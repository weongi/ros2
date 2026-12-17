import rclpy as rp
from rclpy.node import Node
from geometry_msgs.msg import Twist


class Tmp(Node):
	def __init__(self):
		super().__init__('tmp_node')
		self.tmp_pub = self.create_publisher(Twist, '/turtle1/cmd_vel',10)
		self.timer = self.create_timer(0.5, self.timer_callback)

	def timer_callback(self):
		msg = Twist()

		msg.linear.x = 3.0
		msg.linear.y = 2.0
		msg.angular.z = 3.0

		self.tmp_pub.publish(msg)
		self.get_logger().info(f'발행중 : linear.x = {msg.linear.x} y = {msg.linear.y} angular.z ={msg.angular.z} ')


def main(args = None):
	rp.init()
	node = Tmp()
	rp.spin(node)
	node.destroy_node()
	rp.shutdown()


if __name__ == '__main__':
	main()