#!/usr/bin/env python3
"""
添加节点  通过 rt/qt_add_node 话题发送 QtNode_ 消息
"""
import sys
import time
from unitree_sdk2py.core.channel import ChannelPublisher, ChannelFactoryInitialize
sys.path.insert(0, '..')
from idl import QtNode_

TOPIC = "rt/qt_add_node"

def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} networkInterface")
        sys.exit(-1)
    
    ChannelFactoryInitialize(0, sys.argv[1])
    publisher = ChannelPublisher(TOPIC, QtNode_)
    publisher.Init()
    
    msg = QtNode_()
    msg.seq_.data_ = "index:123;"  # 用户设置 (1-10000)
    msg.node_.node_name_.append(1)  # 节点名称
    msg.node_.node_position_x_.append(1.0)  # X 坐标
    msg.node_.node_position_y_.append(1.0)  # Y 坐标
    msg.node_.node_position_z_.append(0.0)  # Z 坐标
    msg.node_.node_yaw_.append(1.57)  # Yaw 角度
    
    # 必须填充，不能为空
    msg.node_.node_attribute_.append(0)
    msg.node_.undefined_.append(0)
    msg.node_.node_state_2_.append(0)
    msg.node_.node_state_3_.append(0)
    
    publisher.Write(msg)
    print("send add node command")
    time.sleep(2)

if __name__ == "__main__":
    main()
