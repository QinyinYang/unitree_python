#!/usr/bin/env python3
"""
多节点循环导航(默认) command=10: 多节点循环导航(默认)命令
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
    msg.command_ = 10  # 10 Multi nodes loop navigation(default) command
    
    publisher.Write(msg)
    print("send multiple nav default command")
    time.sleep(2)

if __name__ == "__main__":
    main()
