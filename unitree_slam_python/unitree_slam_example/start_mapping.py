#!/usr/bin/env python3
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
    msg.command_ = 3  # 3 is to start mapping command
    msg.attribute_ = 0  # B2: 固定值 0
    msg.seq_.data_ = "index:123;"  # 用户设置 (1-10000)
    
    publisher.Write(msg)
    print("send start mapping command")
    time.sleep(2)

if __name__ == "__main__":
    main()
