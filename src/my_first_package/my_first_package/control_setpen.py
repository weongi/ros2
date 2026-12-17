import rclpy as rp
from rclpy.node import Node
from turtlesim.srv import SetPen

class SetPenClient(Node):
	def __init__(self):
		super().__init__('set_pen_client')
		self.pen_client = self.create_client(SetPen, '/turtle1/set_pen')

		while not self.pen_client.wait_for_service(timeout_sec=1.0):
				self.get_logger().info('turtlesim 서버 기다리는중...')



	def send_request(self):
		req = SetPen.Request()
		req.r = 255
		req.g = 0
		req.width = 5
		req.off = 0

		self.future = self.pen_client.call_async(req)
		rp.spin_until_future_complete(self, self.future)
		return self.future.result()

def main(args=None):
	rp.init(args=args)
	client = SetPenClient()
	client.send_request()
	client.get_logger().info('펜 색상을 빨간색으로 변경 완료!')


if __name__ == '__main__':
	main()