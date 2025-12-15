import rclpy
from rclpy.node import Node
from my_interfaces.msg import RobotStatus


class RobotDurumYayincisi(Node):

    def __init__(self):
        super().__init__('robot_durum_yayincisi')
        self.publisher_ = self.create_publisher(RobotStatus,'robot_durumu',10)
        self.timer_ = self.create_timer(1.0, self.timer_callback)
        self.counter_ = 0

    def timer_callback(self):
        msg = RobotStatus()
        msg.id = self.counter_
        msg.status = "Sistem aktif"
        msg.batery_level = 95.5 - (self.counter_ * 0.5)
        self.publisher_.publish(msg)

        self.get_logger().info(f'Yayinlaniyor-> ID: {msg.id}, Batarya: {msg.batery_level}')
        self.counter_ += 1

def main(args=None):
        rclpy.init(args=args)
        node = RobotDurumYayincisi()
        try:
            rclpy.spin(node)
        except KeyboardInterrupt:
            pass
        finally:
            node.destroy_node()
            rclpy.shutdown()

if __name__ == '__main__':
    main()