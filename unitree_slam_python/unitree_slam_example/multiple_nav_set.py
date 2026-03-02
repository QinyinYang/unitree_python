#!/usr/bin/env python3
"""
多节点循环导航(设置) command=11: 多节点循环导航(设置)命令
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
    msg.command_ = 11  # 11 Multi node loop navigation (setting) command
    
    # 循环到节点 0 和节点 3
    msg.node_edge_name_.append(0)  # 目标点名称
    msg.node_edge_name_.append(3)  # 目标点名称
    
    publisher.Write(msg)
    print("send multiple nav set command")
    time.sleep(2)

if __name__ == "__main__":
    main()
