import rclpy as rp
from rclpy.node import Node
from geometry_msgs.msg import Twist

class Tp(Node):
	def __init__(self):
		super().__init__('tp_node')
		self.pup = self.create_publisher(Twist,'/turtle1/cmd_vel',10)
		self.count = 0;
		self.timer = self.create_timer(0.5, self.pup_timer)
	
	def pup_timer(self):
		msg = Twist()
		self.count += 1
		self.get_logger().info(f"실행 횟수: {self.count}")
		if self.count <= 4:
			msg.linear.x = 2.0
		elif self.count == 6:
			self.count = 0
		else :
			msg.angular.z = 3.14
		self.pup.publish(msg)


def main():
	rp.init()
	tp_node = Tp()
	rp.spin(tp_node)
	tp_node.destroy_node()
	rp.shutdown()

if __name__ == "__main__":
	main()
