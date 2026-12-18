import math
import rclpy as rp
from rclpy.node import Node
from turtlesim.msg import Pose
from geometry_msgs.msg import Twist


class Tsp(Node):
    def __init__(self):
        super().__init__('tsp_node')
        self.sub = self.create_subscription(
            Pose, '/turtle1/pose', self.callback_sub, 10
        )
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

    def callback_sub(self, msg):
        msgt = Twist()
        self.get_logger().info(
            f"거북이 좌표: x -> {msg.x:.2f} y -> {msg.y:.2f} theta -> {msg.theta:.2f}"
        )

        # 안전 구역(2 ~ 9) 안쪽이면 직진 (살짝 곡선을 주면 같은 길만 왕복하지 않음)
        if 2.0 <= msg.x <= 9.0 and 2.0 <= msg.y <= 9.0:
            msgt.linear.x = 4.0
            msgt.angular.z = 0.3
        else:
            # 벽 근처: 중앙(5.5, 5.5)을 바라보는 목표 각도 계산
            target_angle = math.atan2(5.5 - msg.y, 5.5 - msg.x)
            angle_diff = math.atan2(
                math.sin(target_angle - msg.theta),
                math.cos(target_angle - msg.theta)
            )

            # 아직 중앙 쪽을 안 보고 있으면 중앙 쪽으로 회전
            if abs(angle_diff) > 0.3:
                msgt.linear.x = 0.0
                msgt.angular.z = 3.0 if angle_diff > 0 else -3.0
            else:
                # 이미 중앙 쪽을 보고 있으면 앞으로 탈출!
                msgt.linear.x = 4.0
                msgt.angular.z = 0.0

        self.pub.publish(msgt)


def main():
    rp.init()
    tsp_node = Tsp()
    rp.spin(tsp_node)
    tsp_node.destroy_node()
    rp.shutdown()


if __name__ == "__main__":
    main()
