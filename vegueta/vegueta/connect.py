import rclpy
from std_msgs.msg import Bool


def call_time():
    pass

def main():
    rclpy.init()
    node = rclpy.create_node("node2")
    pub = node.create_publisher(Bool,"pubVeg",1)
    
    time = node.create_timer(0.001,call_time)
    rclpy.spin
    
    node.destroy_node()

if __name__ == "__main__":
    main()