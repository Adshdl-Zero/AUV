#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
from rclpy.qos import qos_profile_sensor_data


class LinearAccelerationNode(Node):
    def __init__(self):
        super().__init__("linear_acceleration_listener")

        self.create_subscription(
            Imu, "/mavros/imu/data", self.imu_callback, qos_profile_sensor_data
        )

        self.get_logger().info("Linear Acceleration Node Started")

    def imu_callback(self, msg):
        ax = msg.linear_acceleration.x
        ay = msg.linear_acceleration.y
        az = msg.linear_acceleration.z

        self.get_logger().info(f"Accel X: {ax:.3f} | Y: {ay:.3f} | Z: {az:.3f}")


def main():
    rclpy.init()
    node = LinearAccelerationNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
