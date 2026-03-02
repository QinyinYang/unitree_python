#!/usr/bin/env python3
"""
添加边 通过 rt/qt_add_edge 话题发送 QtEdge_ 消息
"""
import sys
import time
from unitree_sdk2py.core.channel import ChannelPublisher, ChannelFactoryInitialize
sys.path.insert(0, '..')
from idl import QtEdge_

TOPIC = "rt/qt_add_edge"

def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} networkInterface")
        sys.exit(-1)
    
    ChannelFactoryInitialize(0, sys.argv[1])
    publisher = ChannelPublisher(TOPIC, QtEdge_)
    publisher.Init()
    
    msg = QtEdge_()
    msg.seq_.data_ = "index:123;"  # 用户设置 (1-10000)
    msg.edge_.edge_name_.append(1)  # 边名称
    msg.edge_.start_node_name_.append(0)  # 起始节点名称
    msg.edge_.end_node_name_.append(1)  # 终止节点名称
    msg.edge_.dog_speed_.append(1.0)  # 行走速度 (0-1)，建议 1
    msg.edge_.edge_state_2_.append(0)  # 遇障行为：0=停止，1=避障，3=重新规划
    
    # 必须填充，不能为空
    msg.edge_.dog_stats_.append(0)
    msg.edge_.edge_length_.append(0.0)
    msg.edge_.dog_back_stats_.append(0)
    msg.edge_.edge_state_.append(0)
    msg.edge_.edge_state_1_.append(0.0)
    msg.edge_.edge_state_3_.append(0)
    msg.edge_.edge_state_4_.append(0)
    
    publisher.Write(msg)
    print("send add edge command")
    time.sleep(2)

if __name__ == "__main__":
    main()
