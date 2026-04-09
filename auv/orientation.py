#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
import math
from tf_transformations import euler_from_quaternion
from rclpy.qos import qos_profile_sensor_data


class OrientationNode(Node):
    def __init__(self):
        super().__init__("orientation_listener")
        self.create_subscription(
            Imu,
            "/mavros/imu/data",
            self.imu_callback,
            qos_profile_sensor_data,
        )

    def imu_callback(self, msg):
        q = msg.orientation
        quat = [q.x, q.y, q.z, q.w]
        roll, pitch, yaw = euler_from_quaternion(quat)

        self.get_logger().info(
            f"Roll: {math.degrees(roll):.2f}, "
            f"Pitch: {math.degrees(pitch):.2f}, "
            f"Yaw: {math.degrees(yaw):.2f}"
        )


def main():
    rclpy.init()
    rclpy.spin(OrientationNode())
    rclpy.shutdown()


if __name__ == "__main__":
    main()
