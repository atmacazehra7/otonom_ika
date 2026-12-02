import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int32

class FrenKontrol(Node):
    def __init__(self):
        super().__init__("acil_fren_sistemi")
        self.create_subscription(Int32, "engel_mesafesi", self.kontrol, 10)

    def kontrol(self, msg):
        if msg.data < 50:
            self.get_logger().warn(f"TEHLIKE ({msg.data} cm)! Acil Fren (AEB) Devrede!")
        else:
            self.get_logger().info(f"Yol acik ({msg.data} cm). Otonom surus aktif.")

def main():
    rclpy.init()
    rclpy.spin(FrenKontrol())
    rclpy.shutdown()
