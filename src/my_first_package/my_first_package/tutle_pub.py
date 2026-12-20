import rclpy as rp
from rclpy.node import Node
from geometry_msgs.msg import Twist

class Tpub(Node):
	def __init__(self):
		super().__init__('t_pub')
		self.pub = self.create_subscription(Twist,'/turtle1/cmd_vel',self.callback,10)


	def callback(self, msg):
		self.get_logger().info(f"linear: x = {msg.linear.x} y = {msg.linear.y} z = {msg.linear.z} angular: x = {msg.angular.x} y = {msg.angular.y} z = {msg.angular.z}")




def main(args = None):
	rp.init(args = args)
	t_pub = Tpub()
	rp.spin(t_pub)
	t_pub.destroy_node()
	rp.shutdown()

if __name__ == "__main__":
	main()