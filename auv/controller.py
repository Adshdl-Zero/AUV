#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from mavros_msgs.msg import OverrideRCIn
from mavros_msgs.srv import SetMode
import time
import threading

PWM_NEUTRAL = 1500
PWM_MAX = 1620
PWM_MIN = 1380

class Controller(Node):
    def __init__(self):
        super().__init__('auv_auto_controller')

        self.pub = self.create_publisher(OverrideRCIn, '/mavros/rc/override', 10)
        self.motor_values = [PWM_NEUTRAL] * 8
        self.running = True
        self.timer = self.create_timer(0.05, self.publish_pwm)

        self.mode_client = self.create_client(SetMode, '/mavros/set_mode')
        while not self.mode_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().warn("Waiting for /mavros/set_mode service...")

        threading.Thread(target=self.auto_sequence, daemon=True).start()

    def publish_pwm(self):
        msg = OverrideRCIn()
        msg.channels = self.motor_values + [0] * (18 - len(self.motor_values))
        self.pub.publish(msg)

    def change_mode(self, mode_name):
        req = SetMode.Request()
        req.custom_mode = mode_name
        future = self.mode_client.call_async(req)
        rclpy.spin_until_future_complete(self, future)
        self.get_logger().info(f"Mode changed to: {mode_name}")

    def set_motion(self, motion):
        self.motor_values = [PWM_NEUTRAL] * 8

        if motion == 'forward':
            self.motor_values[4] = 1750
        elif motion == 'backward':
            self.motor_values[4] = PWM_MIN
        elif motion == 'yaw_right':
            self.motor_values[3] = PWM_MIN
        elif motion == 'yaw_left':
            self.motor_values[3] = PWM_MAX
        elif motion == 'strafe_right':
            self.motor_values[5] = PWM_MIN
        elif motion == 'strafe_left':
            self.motor_values[5] = PWM_MAX
        elif motion == 'ascend':
            self.motor_values[2] = PWM_MAX
        elif motion == 'descend':
            self.motor_values[2] = 1250
        elif motion == 'stop':
            self.motor_values = [PWM_NEUTRAL] * 8

        self.get_logger().info(f"Motion: {motion}, PWM: {self.motor_values}")

    def auto_sequence(self):
        #self.get_logger().info("Waiting 15 seconds before starting sequence...")
        # time.sleep(15)

        self.set_motion("descend")
        time.sleep(2.5)

        #self.change_mode("DEPTH_HOLD")
        self.set_motion("stop")
        time.sleep(0)

        self.set_motion("forward")
        time.sleep(9)

        self.set_motion("stop")
        time.sleep(0)

        self.set_motion("yaw_right")
        time.sleep(1.8)

        self.set_motion("stop")
        time.sleep(0)

        self.set_motion("forward")
        time.sleep(8)

        self.set_motion("stop")
        self.get_logger().info("Sequence finished. Stopping...")
        self.running = False

def main():
    rclpy.init()
    node = Controller()

    try:
        while rclpy.ok() and node.running:
            rclpy.spin_once(node, timeout_sec=0.1)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
