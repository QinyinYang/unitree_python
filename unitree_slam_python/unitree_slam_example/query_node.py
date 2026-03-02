#!/usr/bin/env python3
"""
查询节点 command=2, attribute=1: 查询节点命令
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
    msg.command_ = 2  # 2 is a query instruction
    msg.attribute_ = 1  # 1 is select query node
    msg.floor_index_.append(999)  # 楼层区分，固定值 999
    msg.node_edge_name_.append(999)  # 999=查询全部节点
    
    publisher.Write(msg)
    print("send query node command")
    time.sleep(2)

if __name__ == "__main__":
    main()
