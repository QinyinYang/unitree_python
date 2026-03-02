#!/usr/bin/env python3
"""
启动：python -m unitree_slam_example.demo_b2 eth0
"""

import sys
import os
import math
import tty
import termios
from dataclasses import dataclass
from typing import List

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'unitree_sdk2_python'))

from unitree_sdk2py.core.channel import (
    ChannelPublisher,
    ChannelSubscriber,
    ChannelFactoryInitialize
)

from idl import QtCommand_, QtNode_, QtEdge_, String_, Odometry_


COMMAND_TOPIC = "rt/qt_command"
NOTICE_TOPIC = "rt/qt_notice"
ODOM_TOPIC = "rt/lio_sam_ros2/mapping/re_location_odometry"
ADD_NODE_TOPIC = "rt/qt_add_node"
ADD_EDGE_TOPIC = "rt/qt_add_edge"


@dataclass
class NodeAttribute:
    """节点属性"""
    node_name: int = 0
    node_x: float = 0.0
    node_y: float = 0.0
    node_z: float = 0.0
    node_yaw: float = 0.0


@dataclass
class EdgeAttribute:
    """边属性"""
    edge_name: int = 0
    edge_start: int = 0
    edge_end: int = 0


class SlamDemo:
    """SLAM Demo 主类"""
    
    def __init__(self, network_interface: str):
        self.index = 0
        self.current_odom = None
        self.node_name = 0
        
        self.node_attribute_list: List[NodeAttribute] = []
        self.edge_attribute_list: List[EdgeAttribute] = []
        
        ChannelFactoryInitialize(0, network_interface)
        
        self.pub_qt_command = ChannelPublisher(COMMAND_TOPIC, QtCommand_)
        self.pub_qt_node = ChannelPublisher(ADD_NODE_TOPIC, QtNode_)
        self.pub_qt_edge = ChannelPublisher(ADD_EDGE_TOPIC, QtEdge_)
        
        self.sub_qt_notice = ChannelSubscriber(NOTICE_TOPIC, String_)
        self.sub_odometry = ChannelSubscriber(ODOM_TOPIC, Odometry_)
        
        self.pub_qt_command.Init()
        self.pub_qt_node.Init()
        self.pub_qt_edge.Init()
        
        self.sub_qt_notice.Init(self.qt_notice_handler, 10)
        self.sub_odometry.Init(self.odometry_handler, 1)
        
        self._print_menu()
    
    def _print_menu(self):
        print("***********************  Unitree SLAM Demo ***********************")
        print("------------------         q    w    e         -------------------")
        print("------------------         a    s    d         -------------------")
        print("------------------         z    x    c    v    -------------------")
        print("------------------------------------------------------------------")
        print("------------------ q: 关闭所有 ROS 节点        -------------------")
        print("------------------ w: 开始建图                 -------------------")
        print("------------------ e: 结束建图                 -------------------")
        print("------------------ a: 开始导航                 -------------------")
        print("------------------ s: 暂停导航                 -------------------")
        print("------------------ d: 恢复导航                 -------------------")
        print("------------------ z: 重定位并初始化位姿       -------------------")
        print("------------------ x: 采集节点和边信息         -------------------")
        print("------------------ c: 保存节点和边信息         -------------------")
        print("------------------ v: 删除所有节点和边信息     -------------------")
        print("--------------- 按 Ctrl + C 退出程序           -------------------")
        print("------------------------------------------------------------------")
    
    def odometry_handler(self, msg: Odometry_):
        self.current_odom = msg
    
    def qt_notice_handler(self, msg: String_):
        data = msg.data_
        index_ = self._parse_field(data, "index:")
        notice_ = self._parse_string_field(data, "notice:")
        
        if index_ is None:
            return
        
        if index_ <= 10000:
            feedback_ = self._parse_field(data, "feedback:")
            if feedback_ == 0 or feedback_ == -1:
                print(f"\033[1;31m命令执行失败，index = {index_}\033[0m")
            print(notice_)
        elif index_ == 10001:
            arrive_ = self._parse_field(data, "arrive:")
            print(f" 已到达节点 {arrive_}。{notice_}")
    
    def _parse_field(self, data: str, field: str):
        try:
            begin = data.find(field)
            if begin == -1:
                return None
            end = data.find(";", begin)
            return int(data[begin + len(field):end])
        except (ValueError, IndexError):
            return None
    
    def _parse_string_field(self, data: str, field: str) -> str:
        try:
            begin = data.find(field)
            if begin == -1:
                return ""
            end = data.find(";", begin)
            return data[begin + len(field):end]
        except (ValueError, IndexError):
            return ""
    
    def start_mapping(self):
        self.index += 1
        msg = QtCommand_()
        msg.command_ = 3
        msg.seq_.data_ = f"index:{self.index};"
        self.pub_qt_command.Write(msg)
    
    def end_mapping(self):
        self.index += 1
        msg = QtCommand_()
        msg.command_ = 4
        msg.attribute_ = 0
        msg.seq_.data_ = f"index:{self.index};"
        msg.floor_index_.append(0)
        msg.pcdmap_index_.append(0)
        self.pub_qt_command.Write(msg)
    
    def start_relocation(self):
        self.index += 1
        msg = QtCommand_()
        msg.seq_.data_ = f"index:{self.index};"
        msg.command_ = 6
        self.pub_qt_command.Write(msg)

    def init_pose(self):
        self.index += 1
        msg = QtCommand_()
        msg.seq_.data_ = f"index:{self.index};"
        msg.command_ = 7
        msg.quaternion_x_ = 0.0
        msg.quaternion_y_ = 0.0
        msg.quaternion_z_ = 0.0
        msg.quaternion_w_ = 1.0
        msg.translation_x_ = 0.0
        msg.translation_y_ = 0.0
        msg.translation_z_ = 0.0
        self.pub_qt_command.Write(msg)
    
    def start_navigation(self):
        self.index += 1
        msg = QtCommand_()
        msg.seq_.data_ = f"index:{self.index};"
        msg.command_ = 8
        self.pub_qt_command.Write(msg)
    
    def default_navigation(self):
        self.index += 1
        msg = QtCommand_()
        msg.seq_.data_ = f"index:{self.index};"
        msg.command_ = 10
        self.pub_qt_command.Write(msg)
    
    def close_all_node(self):
        self.index += 1
        msg = QtCommand_()
        msg.seq_.data_ = f"index:{self.index};"
        msg.command_ = 99
        self.pub_qt_command.Write(msg)
    
    def add_node_and_edge(self):
        if self.current_odom is None:
            print("\033[1;31m错误：未接收到里程计数据\033[0m")
            return
        
        odom = self.current_odom
        
        siny_cosp = 2 * (odom.pose_.pose_.orientation_.w_ * odom.pose_.pose_.orientation_.z_ +
                         odom.pose_.pose_.orientation_.x_ * odom.pose_.pose_.orientation_.y_)
        cosy_cosp = 1 - 2 * (odom.pose_.pose_.orientation_.y_ * odom.pose_.pose_.orientation_.y_ +
                             odom.pose_.pose_.orientation_.z_ * odom.pose_.pose_.orientation_.z_)
        
        self.node_name += 1
        
        node_temp = NodeAttribute(
            node_name=self.node_name,
            node_x=odom.pose_.pose_.position_.x_,
            node_y=odom.pose_.pose_.position_.y_,
            node_z=odom.pose_.pose_.position_.z_,
            node_yaw=math.atan2(siny_cosp, cosy_cosp)
        )
        
        self.node_attribute_list.append(node_temp)
        
        print(f"添加节点 - 名称: {self.node_name}  X: {node_temp.node_x:.3f}  "
              f"Y: {node_temp.node_y:.3f}  Z: {node_temp.node_z:.3f}  Yaw: {node_temp.node_yaw:.3f}")
        
        if self.node_name >= 2:
            self.add_edge(self.node_name - 1, self.node_name - 1, self.node_name)
    
    def add_edge(self, edge_name: int, start_node: int, end_node: int):
        edge_temp = EdgeAttribute(edge_name=edge_name, edge_start=start_node, edge_end=end_node)
        self.edge_attribute_list.append(edge_temp)
        print(f"添加边 - 名称: {edge_name}  起点: {start_node}  终点: {end_node}")
        print("-" * 74)
    
    def save_node_and_edge(self):
        if len(self.edge_attribute_list) == 0:
            print("\033[1;31m拓扑图中的边数量为 0\033[0m")
            return
        
        node_msg = QtNode_()
        self.index += 1
        node_msg.seq_.data_ = f"index:{self.index};"
        
        for node in self.node_attribute_list:
            node_msg.node_.node_name_.append(node.node_name)
            node_msg.node_.node_position_x_.append(node.node_x)
            node_msg.node_.node_position_y_.append(node.node_y)
            node_msg.node_.node_position_z_.append(node.node_z)
            node_msg.node_.node_yaw_.append(node.node_yaw)
            node_msg.node_.node_attribute_.append(0)
            node_msg.node_.undefined_.append(0)
            node_msg.node_.node_state_2_.append(0)
            node_msg.node_.node_state_3_.append(0)
        
        self.pub_qt_node.Write(node_msg)
        
        edge_msg = QtEdge_()
        self.index += 1
        edge_msg.seq_.data_ = f"index:{self.index};"
        
        for edge in self.edge_attribute_list:
            edge_msg.edge_.edge_name_.append(edge.edge_name)
            edge_msg.edge_.start_node_name_.append(edge.edge_start)
            edge_msg.edge_.end_node_name_.append(edge.edge_end)
            edge_msg.edge_.edge_length_.append(0.0)
            edge_msg.edge_.dog_speed_.append(1.0)
            edge_msg.edge_.edge_state_2_.append(0)
            edge_msg.edge_.dog_stats_.append(0)
            edge_msg.edge_.dog_back_stats_.append(0)
            edge_msg.edge_.edge_state_.append(0)
            edge_msg.edge_.edge_state_1_.append(0.0)
            edge_msg.edge_.edge_state_3_.append(0)
            edge_msg.edge_.edge_state_4_.append(0)
        
        self.pub_qt_edge.Write(edge_msg)
    
    def delete_all_node(self):
        self.index += 1
        msg = QtCommand_()
        msg.seq_.data_ = f"index:{self.index};"
        msg.command_ = 1
        msg.attribute_ = 1
        msg.node_edge_name_.append(999)
        self.pub_qt_command.Write(msg)
    
    def delete_all_edge(self):
        self.index += 1
        msg = QtCommand_()
        msg.seq_.data_ = f"index:{self.index};"
        msg.command_ = 1
        msg.attribute_ = 2
        msg.node_edge_name_.append(999)
        self.pub_qt_command.Write(msg)
    
    def pause_navigation(self):
        self.index += 1
        msg = QtCommand_()
        msg.seq_.data_ = f"index:{self.index};"
        msg.command_ = 13
        self.pub_qt_command.Write(msg)
    
    def recover_navigation(self):
        self.index += 1
        msg = QtCommand_()
        msg.seq_.data_ = f"index:{self.index};"
        msg.command_ = 14
        self.pub_qt_command.Write(msg)
    
    def key_detection(self) -> str:
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(sys.stdin.fileno())
            ch = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        print(f"\033[1;32m按键 '{ch}' 被按下\033[0m")
        return ch
    
    def key_execute(self):
        try:
            while True:
                current_key = self.key_detection()
                
                if current_key == 'q':
                    self.close_all_node()
                elif current_key == 'w':
                    self.delete_all_node()
                    self.delete_all_edge()
                    self.node_attribute_list.clear()
                    self.edge_attribute_list.clear()
                    self.start_mapping()
                    self.node_name = 0
                elif current_key == 'e':
                    self.end_mapping()
                elif current_key == 'a':
                    self.start_relocation()
                    self.start_navigation()
                    self.init_pose()
                    self.default_navigation()
                elif current_key == 's':
                    self.pause_navigation()
                elif current_key == 'd':
                    self.recover_navigation()
                elif current_key == 'z':
                    self.delete_all_node()
                    self.delete_all_edge()
                    self.start_relocation()
                    self.start_navigation()
                    self.init_pose()
                elif current_key == 'x':
                    self.add_node_and_edge()
                elif current_key == 'c':
                    self.save_node_and_edge()
                    self.node_attribute_list.clear()
                    self.edge_attribute_list.clear()
                    self.node_name = 0
                elif current_key == 'v':
                    self.delete_all_node()
                    self.delete_all_edge()
                    self.node_name = 0
                elif current_key == '\x03':
                    break
        except KeyboardInterrupt:
            print("\n程序被用户中断")


def main():
    if len(sys.argv) < 2:
        print("用法: python -m unitree_slam_example.demo_b2 <network_interface>")
        print("例如: python -m unitree_slam_example.demo_b2 eth0")
        sys.exit(1)
    
    network_interface = sys.argv[1]
    print(f"使用网络接口: {network_interface}")
    
    slam_demo = SlamDemo(network_interface)
    slam_demo.key_execute()


if __name__ == "__main__":
    main()
