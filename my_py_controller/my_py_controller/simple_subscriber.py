import rclpy
from rclpy.node import Node
from my_interfaces.msg import RobotStatus

class RobotDurumDinleyicisi(Node):

    def __init__(self):
        super().__init__('robot_durum_dinleyicisi')
        self.subscription_ = self.create_subscription(RobotStatus, 'robot_durumu', self.listener_callback, 10)
        self.subscription_
        
    def listener_callback(self, msg):
        gelen_id = msg.id
        gelen_durum = msg.status
        gelen_pil = msg.batery_level

        self.get_logger().info(f'Mesaj alindi: {gelen_durum}, Durum: {gelen_durum}, Pil: {gelen_pil}')

def main(args=None):
    rclpy.init(args=args)
    node = RobotDurumDinleyicisi()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == "__main__":
    main()