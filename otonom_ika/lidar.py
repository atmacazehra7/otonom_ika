import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int32

class LidarSensor(Node):
    def __init__(self):
        super().__init__("lidar_sensoru")
        self.pub = self.create_publisher(Int32, "engel_mesafesi", 10)
        self.mesafe = 120
        self.create_timer(1.0, self.yayinla)

    def yayinla(self):
        msg = Int32()
        msg.data = self.mesafe
        self.pub.publish(msg)
        self.get_logger().info(f"Engel Mesafesi: {self.mesafe} cm")
        self.mesafe = 120 if self.mesafe <= 20 else self.mesafe - 25

def main():
    rclpy.init()
    rclpy.spin(LidarSensor())
    rclpy.shutdown()
