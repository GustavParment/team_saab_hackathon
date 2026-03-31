#! /usr/bin/env python3
"""This script is used to control the flappy bird in Gazebo using arrow keys."""
import threading
import rospy
from geometry_msgs.msg import Wrench
from pynput import keyboard
from pynput.keyboard import Key


class KeyDrive():
     
       
    """Class to teleoperate the robot using keyboard."""
    def __init__(self, use_auto_fly=False):
        self.fly_force = 7000
        self.dip_force = -5000
        self.force_pub = rospy.Publisher('/force', Wrench, queue_size=10)
        if use_auto_fly:
            threading.Thread(target=self.auto_fly, daemon=True).start()
        else:
            threading.Thread(target=self.keyboard_listener, daemon=True).start()

    def fly(self):
        """Fly the bird."""
        force = Wrench()
        force.force.z = self.fly_force
        self.force_pub.publish(force)

    def dip(self):
        """Dip the bird."""
        force = Wrench()
        force.force.z = self.dip_force
        self.force_pub.publish(force)


    def key_press(self, key):
        """Listen for key press."""
        if key == Key.up:
            self.fly()

    def key_release(self, key):
        """Listen for key release."""
        if key == Key.up:
            self.dip()

    # def keyboard_update(self, _):
    #     """Keyboard Listener for a press and release."""

    #     with keyboard.Listener(on_press=self.key_press) as listener_for_key_press:
    #         listener_for_key_press.join()

    #     with keyboard.Listener(on_release=self.key_release) as listener_for_key_release:
    #         listener_for_key_release.join()


    def keyboard_listener(self):
        with keyboard.Listener(
            on_press=self.key_press,
            on_release=self.key_release
        ) as listener:
            listener.join()

    def kill_node(self):
        """Function to kill the ROS node."""
        rospy.signal_shutdown("Done")

    def auto_fly(self):
        import time
        while not rospy.is_shutdown():
            self.fly()
            time.sleep(1.7)
            self.dip()
            time.sleep(1)
        


if __name__ == '__main__':

    rospy.init_node('flyer_node', anonymous=True)
    KeyDrive(use_auto_fly=True)
    rospy.spin()
