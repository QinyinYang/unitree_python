#!/usr/bin/env python3
"""
结束建图 command=4: 结束建图命令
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
    msg.command_ = 4  # 4 is the end mapping command
    msg.seq_.data_ = "index:123;"
    msg.floor_index_.append(0)  # 楼层号，固定值 0
    msg.pcdmap_index_.append(0)  # PCD 地图号，固定值 0
    
    publisher.Write(msg)
    print("send end mapping command")
    time.sleep(2)

if __name__ == "__main__":
    main()
