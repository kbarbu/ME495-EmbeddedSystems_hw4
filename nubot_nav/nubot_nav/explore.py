"""
Explore the map by visiting random points.

Uses the Nav2 Simple Commander. Main loop: picks a random direction, finds the
goal, Nav2 gets the path to the goal, and then drives there.

TRANSFORMS:
+ map -> base_link

"""

import math
import random
import sys

from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
import tf2_ros
from tf2_ros.buffer import Buffer
from tf2_ros.transform_listener import TransformListener


class explore(Node):
    """Explore the map by driving to random points."""

    def __init__(self):
        super().__init__('explore')

        self.step = 5.0
        self.timeout = 30.0

        self.nav = BasicNavigator()

        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self.nav)

    def run(self):
        """Keep driving to random points."""
        self.nav.waitUntilNav2Active(localizer='slam_toolbox')

        while True:
            robot = self.robot_pos()
            if robot is None:
                # Wait for transforms
                rclpy.spin_once(self.nav, timeout_sec=0.1)
                continue

            start, goal = self.random_goal(robot)

            # No path means there is a wall in the way
            path = self.nav.getPath(start, goal, use_start=True)
            if path is None:
                continue

            # The smoothed path also checks for collisions
            if self.nav.smoothPath(path, smoother_id='simple_smoother',
                                   check_for_collision=False) is None:
                continue

            if self.nav.goToPose(goal) is None:
                continue

            # BEGIN_CITATION [3]
            while not self.nav.isTaskComplete():
                feedback = self.nav.getFeedback()
                if feedback.navigation_time.sec > self.timeout:
                    self.nav.cancelTask()

            result = self.nav.getResult()
            if result == TaskResult.SUCCEEDED:
                self.get_logger().info('Goal succeeded!')
            elif result == TaskResult.CANCELED:
                self.get_logger().info('Goal was canceled!')
            elif result == TaskResult.FAILED:
                self.get_logger().info('Goal failed!')
            # END_CITATION [3]

    def robot_pos(self):
        """
        Find where the robot is on the map.

        Returns
        -------
            The (x, y) position of the robot or None

        """
        try:
            robot = self.tf_buffer.lookup_transform('map', 'base_link', rclpy.time.Time())
        except (tf2_ros.LookupException, tf2_ros.ConnectivityException,
                tf2_ros.ExtrapolationException):
            return None
        return robot.transform.translation.x, robot.transform.translation.y

    def set_pose(self, x, y):
        """
        Create a pose in the map frame.

        Args:
        ----
            x: The x coordinate of the pose
            y: The y coordinate of the pose

        Returns
        -------
            PoseStamped of (x, y)

        """
        pose = PoseStamped()
        pose.header.frame_id = 'map'
        pose.header.stamp = self.nav.get_clock().now().to_msg()
        pose.pose.position.x = x
        pose.pose.position.y = y
        pose.pose.orientation.w = 1.0
        return pose

    def random_goal(self, robot):
        """
        Pick a random direction and step.

        Args:
        ----
            robot: The (x, y) position of the robot

        Returns
        -------
            (start, goal) PoseStamped of the robot and the goal

        """
        # To get a distance of exactly size self.step
        angle = random.uniform(-math.pi, math.pi)
        x = robot[0] + self.step * math.cos(angle)
        y = robot[1] + self.step * math.sin(angle)
        return self.set_pose(robot[0], robot[1]), self.set_pose(x, y)


def main(args=None):
    """Start the node."""
    try:
        with rclpy.init(args=args):
            node = explore()

            node.run()
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main(sys.argv)
