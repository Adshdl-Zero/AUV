#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import FluidPressure
from rclpy.qos import qos_profile_sensor_data


class PressureNode(Node):
    def __init__(self):
        super().__init__("pressure_listener")
        self.create_subscription(
            FluidPressure,
            "/mavros/imu/static_pressure",
            self.callback,
            qos_profile_sensor_data,
        )

    def callback(self, msg):
        pressure_pa = msg.fluid_pressure

        # Water density (kg/m^3)
        rho = 997.0
        g = 9.80665
        surface_pressure = 101325.0  # Pa

        depth = (pressure_pa - surface_pressure) / (rho * g)

        self.get_logger().info(f"Pressure: {pressure_pa:.2f} Pa | Depth: {depth:.2f} m")


def main():
    rclpy.init()
    node = PressureNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
