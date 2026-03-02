# unitree_slam_python

Unitree SLAM Python 版本 - 基于 `unitree_slam` C++ 项目转换

## 项目结构

```
unitree_slam_python/
├── README.md                    # 项目说明
├── requirements.txt             # Python 依赖
├── setup.py                     # 安装脚本
├── unitree_slam_example/        # 示例程序
│   ├── __init__.py
│   ├── slam_client.py           # SLAM 客户端基类
│   └── demo_b2.py               # B2 机器人完整 Demo
├── ros2_msg/                    # ROS2 消息定义（参考用）
│   ├── unitree_interfaces/
│   └── graph_msg/
├── idl/                         # Python DDS 消息类型
│   ├── __init__.py
│   ├── slam_msgs.py             # 手动定义的消息类型
│   └── idl_templates/           # IDL 文件模板（Ubuntu 上使用）
└── docs/                        # 文档
    ├── UBUNTU_SETUP.md          # Ubuntu 环境配置
    ├── IDL_GENERATION.md        # IDL 生成说明
    └── NEXT_STEPS.md            # 后续操作步骤
```

## 快速开始

### 安装

```bash
# 安装 unitree_sdk2_python
cd ../unitree_sdk2_python
pip install -e .

# 安装本项目
cd ../unitree_slam_python
pip install -e .
```

### 运行

```bash
python -m unitree_slam_example.demo_b2 <网络接口>
# 例如: python -m unitree_slam_example.demo_b2 eth0
```

### 按键说明

| 按键 | 功能 |
|------|------|
| q | 关闭所有 ROS 节点 |
| w | 开始建图 |
| e | 结束建图 |
| a | 开始导航 |
| s | 暂停导航 |
| d | 恢复导航 |
| z | 重定位并初始化位姿 |
| x | 采集节点和边信息 |
| c | 保存节点和边信息 |
| v | 删除所有节点和边 |

## 文档

- [Ubuntu 环境配置](docs/UBUNTU_SETUP.md)
- [IDL 生成说明](docs/IDL_GENERATION.md)
- [后续操作步骤](docs/NEXT_STEPS.md)
