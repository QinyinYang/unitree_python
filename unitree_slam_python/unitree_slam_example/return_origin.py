#!/usr/bin/env python3
"""
返回起点 command=15: 返回起始节点命令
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
    msg.command_ = 15  # 15 The command to return to the starting node
    
    publisher.Write(msg)
    print("send return origin command")
    time.sleep(2)

if __name__ == "__main__":
    main()
