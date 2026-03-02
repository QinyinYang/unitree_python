"""
Unitree SLAM Qt 消息类型定义（仅 SLAM 专用消息）

标准消息类型（String_, Odometry_ 等）从 unitree_sdk2py.idl 导入。
本文件仅定义 SLAM 专用的 Qt 消息类型。

注意：在 Ubuntu 上使用 idlc 生成正式版本后，应替换此文件中的定义。
"""

from dataclasses import dataclass, field
from typing import Sequence
from cyclonedds.idl import IdlStruct
from cyclonedds.idl.annotations import final, autoid

# 从 SDK 导入标准消息类型
from unitree_sdk2py.idl.std_msgs.msg.dds_ import String_


@final
@autoid("sequential")
@dataclass
class Node_(IdlStruct, typename="graph_msg.msg.dds_.Node_"):
    """graph_msg/Node - 拓扑节点"""
    node_name_: Sequence[int] = field(default_factory=list)
    node_position_x_: Sequence[float] = field(default_factory=list)
    node_position_y_: Sequence[float] = field(default_factory=list)
    node_position_z_: Sequence[float] = field(default_factory=list)
    node_yaw_: Sequence[float] = field(default_factory=list)
    node_attribute_: Sequence[int] = field(default_factory=list)
    undefined_: Sequence[int] = field(default_factory=list)
    node_state_2_: Sequence[int] = field(default_factory=list)
    node_state_3_: Sequence[int] = field(default_factory=list)


@final
@autoid("sequential")
@dataclass
class Edge_(IdlStruct, typename="graph_msg.msg.dds_.Edge_"):
    """graph_msg/Edge - 拓扑边"""
    edge_name_: Sequence[int] = field(default_factory=list)
    start_node_name_: Sequence[int] = field(default_factory=list)
    end_node_name_: Sequence[int] = field(default_factory=list)
    edge_length_: Sequence[float] = field(default_factory=list)
    dog_stats_: Sequence[int] = field(default_factory=list)
    dog_back_stats_: Sequence[int] = field(default_factory=list)
    dog_speed_: Sequence[float] = field(default_factory=list)
    edge_state_: Sequence[int] = field(default_factory=list)
    edge_state_1_: Sequence[float] = field(default_factory=list)
    edge_state_2_: Sequence[int] = field(default_factory=list)
    edge_state_3_: Sequence[int] = field(default_factory=list)
    edge_state_4_: Sequence[int] = field(default_factory=list)


@final
@autoid("sequential")
@dataclass
class QtCommand_(IdlStruct, typename="unitree_interfaces.msg.dds_.QtCommand_"):
    """unitree_interfaces/QtCommand - SLAM 命令"""
    command_: int = 0
    seq_: String_ = field(default_factory=String_)
    attribute_: int = 0
    floor_index_: Sequence[int] = field(default_factory=list)
    pcdmap_index_: Sequence[int] = field(default_factory=list)
    topomap_index_: Sequence[int] = field(default_factory=list)
    node_edge_name_: Sequence[int] = field(default_factory=list)
    quaternion_x_: float = 0.0
    quaternion_y_: float = 0.0
    quaternion_z_: float = 0.0
    quaternion_w_: float = 1.0
    euler_roll_: float = 0.0
    euler_pitch_: float = 0.0
    euler_yaw_: float = 0.0
    translation_x_: float = 0.0
    translation_y_: float = 0.0
    translation_z_: float = 0.0
    state_1_: Sequence[int] = field(default_factory=list)
    state_2_: Sequence[float] = field(default_factory=list)


@final
@autoid("sequential")
@dataclass
class QtNode_(IdlStruct, typename="unitree_interfaces.msg.dds_.QtNode_"):
    """unitree_interfaces/QtNode - 添加节点"""
    seq_: String_ = field(default_factory=String_)
    node_: Node_ = field(default_factory=Node_)


@final
@autoid("sequential")
@dataclass
class QtEdge_(IdlStruct, typename="unitree_interfaces.msg.dds_.QtEdge_"):
    """unitree_interfaces/QtEdge - 添加边"""
    seq_: String_ = field(default_factory=String_)
    edge_: Edge_ = field(default_factory=Edge_)
