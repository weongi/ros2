import rclpy as rp
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose


class Tps(Node):
	def __init__(self):
		super().__init__('turtle_pub_sub_node')
		self.pose = None
		self.sub = self.create_subscription(Pose, 'turtle1/pose', self.callback_sub,10)
		self.pub = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)
		self.timer = self.create_timer(0.5, self.callback_timer)

	def callback_sub(self,msg):
		self.pose = msg
		self.get_logger().info(f"{self.pose.x}")

	def callback_timer(self):
		if self.pose is None:
			return 

		s = Twist()
		s.linear.x = 4.0
		s.angular.z = 5.0
		self.pub.publish(s)



def main(args = None):
	rp.init(args = args)
	tps_node = Tps()
	rp.spin(tps_node)
	tps_node.destroy_node()
	rp.shutdown()

if __name__ == "__main__":
	main()

		