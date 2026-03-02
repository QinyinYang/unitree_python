#!/usr/bin/env python3
"""
删除节点 command=1, attribute=1: 删除节点命令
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
    msg.command_ = 1  # 1 is a delete instruction
    msg.attribute_ = 1  # 1 is select delete node
    msg.node_edge_name_.append(1)  # 要删除的节点名称，999=删除全部
    
    publisher.Write(msg)
    print("send delete node command")
    time.sleep(2)

if __name__ == "__main__":
    main()
