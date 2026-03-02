#!/usr/bin/env python3
"""
位姿初始化 command=7: 位姿初始化命令
"""
import sys
import time
from unitree_sdk2py.core.channel import ChannelPublisher, ChannelFactoryInitialize
sys.path.insert(0, '..')
from idl import QtCommand_

TOPIC = "rt/qt_command"

def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} networkInterface")
        sys.exit(-1)
    
    ChannelFactoryInitialize(0, sys.argv[1])
    publisher = ChannelPublisher(TOPIC, QtCommand_)
    publisher.Init()
    
    msg = QtCommand_()
    msg.seq_.data_ = "index:123;"
    msg.command_ = 7  # 7 is the pose initialization instruction
    
    # Quaternion
    msg.quaternion_x_ = 0.0
    msg.quaternion_y_ = 0.0
    msg.quaternion_z_ = 0.0
    msg.quaternion_w_ = 1.0
    # Translation
    msg.translation_x_ = 0.0
    msg.translation_y_ = 0.0
    msg.translation_z_ = 0.0
    
    publisher.Write(msg)
    print("send pose init command")
    time.sleep(2)

if __name__ == "__main__":
    main()
