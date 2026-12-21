import rclpy as rp 
from rclpy.node import Node
from turtlestim.msg import Pose
from std_msgs.msg import Bool

class Tts(Node):
	def __init__(self):
		super().__init__('one_node_two_sub')
		self.sub = self.create_subscription(Pose, 'turtle1/pose',callback_pose,10)
		self.sub2 = self.create_subscription()