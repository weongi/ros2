import rclpy as rp
from rclpy.node import Node
from geometry_msgs.msg import Twist


class Tcv(Node):
	def __init__(self):
		super().__init__('tcv_sub')
		self.tcv_sub = self.create_subscription(Twist, '/turtle1/cmd_vel', self.callback_tcv,10)


	def callback_tcv(self,msg):
		self.get_logger().info(f'거북이 속도 -> linear : x = {msg.linear.x}, y = {msg.linear.y}, z = {msg.linear.z}, angular : x = {msg.angular.x}, y = {msg.angular.y}, z = {msg.angular.z}')


def main(args = None):
	rp.init(args = args)
	sub = Tcv()
	rp.spin(sub)
	sub.destroy_node()
	rp.shutdown()




if __name__ == '__main__':
	main()