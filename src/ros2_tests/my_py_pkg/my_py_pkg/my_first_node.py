# Copyright 2022 Bruno Campos
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
# THE SOFTWARE.

"""Minimal ROS2 node that logs a counter on a fixed timer."""

import rclpy
from rclpy.node import Node


class MyNode(Node):
    """Template node: logs an incrementing counter every 0.5 s."""

    def __init__(self):
        """Create the node and start the timer."""
        super().__init__('py_test')
        self.counter = 0
        self.get_logger().info('hello world')
        self.create_timer(0.5, self.timer_callback)

    def timer_callback(self):
        """Increment the counter and log it."""
        self.counter += 1
        self.get_logger().info(f'test {self.counter}')


def main(args=None):
    """Run the node until it is interrupted."""
    rclpy.init(args=args)  # initialize communication
    node = MyNode()
    try:
        rclpy.spin(node)  # process callbacks until shutdown
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()  # end communication


if __name__ == '__main__':
    main()
