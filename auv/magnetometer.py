#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import MagneticField
from rclpy.qos import qos_profile_sensor_data


class MagnetometerNode(Node):
    def __init__(self):
        super().__init__("magnetometer_listener")

        self.create_subscription(
            MagneticField, "/mavros/imu/mag", self.mag_callback, qos_profile_sensor_data
        )

        self.get_logger().info("Magnetometer Node Started")

    def mag_callback(self, msg):
        m = msg.magnetic_field

        self.get_logger().info(
            f"Mag X: {m.x*1e6:.2f} | Y: {m.y*1e6:.2f} | Z: {m.z*1e6:.2f}"
        )


def main():
    rclpy.init()
    node = MagnetometerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
