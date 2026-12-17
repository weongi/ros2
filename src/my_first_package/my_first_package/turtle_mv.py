import rclpy as rp 
from rclpy.node import Node
from turtlesim.msg import Pose
from turtlesim.srv import SetPen

class Mv(Node):
	def __init__(self):
		super().__init__('mv_m_topic')
		self.mv_topic = self.create_subscription(Pose,'/turtle1/pose',self.callback_pose,10)
		self.mv_cli = self.create_client(SetPen,'/turtle1/set_pen')
		self.is_red = False
	def callback_pose(self,msg):
		self.get_logger().info(f'거북이 위치 -> x: {msg.x:.2f}, y:{msg.y:.2f}')
		
		if msg.x > 8.0 and not self.is_red:
			self.is_red = True
			req = SetPen.Request()
			req.r = 255
			req.g = 0
			req.b = 0
			self.mv_cli.call_async(req)
			self.get_logger().warn('오른쪽 벽 접근! 빨간색으로 변경!')
		elif msg.x <= 8.0 and self.is_red:
			self.is_red = False
			req = SetPen.Request()
			req.r = 0
			req.g = 255
			req.b = 0
			self.mv_cli.call_async(req)
			self.get_logger().warn('원상복구  그린색으로 변경!')
def main(args = None):
	rp.init(args=args)
	node = Mv()
	rp.spin(node)
	node.destroy_node()
	rp.shutdown()

if __name__ == '__main__':
	main()
