import rclpy as rp
from rclpy.node import Node
from turtlesim.srv import Spawn

class Tcs(Node):
	def __init__(self):
		super().__init__("tcs_node")
		self.cli = self.create_client(Spawn, 'spawn')

		while not self.cli.wait_for_service(timeout_sec =1.0):
			self.get_logger().info("서버기다리는중")
	def send_cli(self, x, y):
		req = Spawn.Request()
		req.x = x
		req.y = y

		future = self.cli.call_async(req)
		rp.spin_until_future_complete(self,future)
		respon = future.result()
		return respon

def main():
	rp.init()
	tcs_node = Tcs()
	respon = tcs_node.send_cli(5.0, 6.0)
	tcs_node.destroy_node()
	rp.shutdown()


if __name__ == '__main__':
	main()