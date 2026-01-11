#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
from geometry_msgs.msg import Twist

class BatteryLEDController(Node):
    def __init__(self):
        super().__init__("battery_led_controller")

        self.cmd_pub = self.create_publisher(Twist, "/turtle1/cmd_vel", 10)
        self.pose_sub = self.create_subscription(Pose, "/turtle1/pose", self.pose_callback, 10)

        self.get_logger().info("Battery LED Controller Started")

    def pose_callback(self, pose: Pose):
        cmd = Twist()
        if pose.x > 9.0 or pose.x < 2.0 or pose.y > 9.0 or pose.y < 2.0:
            cmd.linear.x = 1.0
            cmd.angular.z = 0.9   # LED ON behavior
        else:
            cmd.linear.x = 5.0
            cmd.angular.z = 0.0   # LED OFF behavior
        self.cmd_pub.publish(cmd)

def main():
    rclpy.init()
    node = BatteryLEDController()
    rclpy.spin(node)
    rclpy.shutdown()