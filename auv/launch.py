#!/usr/bin/env python3
import subprocess
import time
import rclpy
from rclpy.node import Node
from mavros_msgs.srv import CommandBool, SetMode

class AutoLaunch(Node):
    def __init__(self):
        super().__init__('auto_launch')
        self.declare_parameter('fcu_url', '/dev/ttyACM0:57600')

        # Start MAVROS
        self.get_logger().info("Starting MAVROS...")
        subprocess.Popen(["ros2", "launch", "mavros", "apm.launch", f"fcu_url:={self.get_parameter('fcu_url').value}"])
        time.sleep(10)

        # Create service clients
        self.arm_client = self.create_client(CommandBool, '/mavros/cmd/arming')
        self.mode_client = self.create_client(SetMode, '/mavros/set_mode')

        # Wait for services
        self.get_logger().info("Waiting for services...")
        self.arm_client.wait_for_service()
        self.mode_client.wait_for_service()

        # Set mode
        self.set_mode('STABALIZE')

        # Arm
        self.arm_vehicle(True)

        # Start AUV controller
        self.get_logger().info("Starting AUV controller...")
        subprocess.Popen(["ros2", "run", "auv", "controller"])

        # Start the test
#        self.get_logger().info("Starting test...")
#        subprocess.Popen(["ros2", "run", "auv", "test"])

    def set_mode(self, mode):
        req = SetMode.Request()
        req.custom_mode = mode
        self.mode_client.call_async(req)
        self.get_logger().info(f"Mode set to {mode}")

    def arm_vehicle(self, arm=True):
        req = CommandBool.Request()
        req.value = arm
        self.arm_client.call_async(req)
        self.get_logger().info("Arming command sent")

def main():
    rclpy.init()
    node = AutoLaunch()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()

