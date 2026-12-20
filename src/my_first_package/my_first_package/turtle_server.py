import rclpy as rp
from rclpy.node import Node
from turtlesim.srv import Spawn


class Tsr(Node):
	def __init__(self):
		super().__init__('spaw_server_node')
		self.server = self.create_service(Spawn, '/my_spawn', self.callback_server)


	def callback_server(self, request, response):

		return response


def main(args = None):
	rp.init()
	ss_node = Tsr()
	rp.spin(ss_node)
	ss_node.destroy_node()
	rp.shutdown()


if __name__ == "__main__":
	main()
