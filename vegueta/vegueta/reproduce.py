import rclpy
from std_msgs.msg import Bool
import pygame
import time
def callback(msg:Bool):
    
    
    
    #if msg.data == True:
        

def main():
    rclpy.init()
    
    node = rclpy.create_node("node1")
    sub = node.create_subscription(Bool,"/pubVeg",callback,10)
    
    pygame.mixer.init()
    pygame.mixer.music.load("a1.mp3")
    pygame.mixer.music.play()
    
    rclpy.spin(node)
    rclpy.shutdown()
    node.destroy_node()

if __name__ == "__main__":
    main()