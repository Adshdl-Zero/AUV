#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
from rclpy.qos import qos_profile_sensor_data


class AngularVelocityNode(Node):
    def __init__(self):
        super().__init__("angular_velocity_listener")

        self.create_subscription(
            Imu, "/mavros/imu/data", self.imu_callback, qos_profile_sensor_data
        )

        self.get_logger().info("Angular Velocity Node Started")

    def imu_callback(self, msg):
        wx = msg.angular_velocity.x
        wy = msg.angular_velocity.y
        wz = msg.angular_velocity.z

        self.get_logger().info(
            f"Roll rate: {wx:.4f} | Pitch rate: {wy:.4f} | Yaw rate: {wz:.4f}"
        )


def main():
    rclpy.init()
    node = AngularVelocityNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
