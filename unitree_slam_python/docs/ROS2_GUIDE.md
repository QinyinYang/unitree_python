# ROS2 环境操作指南

本指南详细说明在 Ubuntu/ROS2 环境中完成 SLAM Python 项目的剩余工作。

---

## 第一步：环境准备

### 1.1 安装 ROS2 Humble

```bash
# 设置 Locale
sudo apt update && sudo apt install locales
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8

# 添加 ROS2 源
sudo apt install software-properties-common curl -y
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(lsb_release -cs) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null

# 安装 ROS2 Humble
sudo apt update
sudo apt install ros-humble-desktop -y

# 配置环境
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

### 1.2 安装 CycloneDDS

```bash
# 安装 ROS2 CycloneDDS
sudo apt install ros-humble-rmw-cyclonedds-cpp -y

# 安装 Python CycloneDDS
pip3 install cyclonedds
```

### 1.3 验证安装

```bash
# 验证 ROS2
ros2 --version

# 验证 idlc
which idlc
# 如果找不到，安装：
pip3 install cyclonedds
```

---

## 第二步：复制项目到 Ubuntu

```bash
# 方法 1：USB 复制
# 将 unitree_python 文件夹复制到 Ubuntu

# 方法 2：Git（如果使用版本控制）
git clone <your-repo-url>

# 进入项目目录
cd ~/unitree_python/unitree_slam_python
```

---

## 第三步：创建 IDL 文件

在 `idl/` 目录下创建以下 IDL 文件：

### 3.1 创建 QtCommand_.idl

```bash
cat > idl/QtCommand_.idl << 'EOF'
module std_msgs {
  module msg {
    module dds_ {
      struct String_ {
        string data_;
      };
    };
  };
};

module unitree_interfaces {
  module msg {
    module dds_ {
      struct QtCommand_ {
        octet command_;
        std_msgs::msg::dds_::String_ seq_;
        octet attribute_;
        sequence<unsigned short> floor_index_;
        sequence<unsigned short> pcdmap_index_;
        sequence<unsigned short> topomap_index_;
        sequence<unsigned short> node_edge_name_;
        float quaternion_x_;
        float quaternion_y_;
        float quaternion_z_;
        float quaternion_w_;
        float euler_roll_;
        float euler_pitch_;
        float euler_yaw_;
        float translation_x_;
        float translation_y_;
        float translation_z_;
        sequence<unsigned short> state_1_;
        sequence<float> state_2_;
      };
    };
  };
};
EOF
```

### 3.2 创建 QtNode_.idl

```bash
cat > idl/QtNode_.idl << 'EOF'
module std_msgs {
  module msg {
    module dds_ {
      struct String_ {
        string data_;
      };
    };
  };
};

module graph_msg {
  module msg {
    module dds_ {
      struct Node_ {
        sequence<unsigned short> node_name_;
        sequence<float> node_position_x_;
        sequence<float> node_position_y_;
        sequence<float> node_position_z_;
        sequence<float> node_yaw_;
        sequence<unsigned short> node_attribute_;
        sequence<unsigned short> undefined_;
        sequence<unsigned short> node_state_2_;
        sequence<unsigned short> node_state_3_;
      };
    };
  };
};

module unitree_interfaces {
  module msg {
    module dds_ {
      struct QtNode_ {
        std_msgs::msg::dds_::String_ seq_;
        graph_msg::msg::dds_::Node_ node_;
      };
    };
  };
};
EOF
```

### 3.3 创建 QtEdge_.idl

```bash
cat > idl/QtEdge_.idl << 'EOF'
module std_msgs {
  module msg {
    module dds_ {
      struct String_ {
        string data_;
      };
    };
  };
};

module graph_msg {
  module msg {
    module dds_ {
      struct Edge_ {
        sequence<unsigned short> edge_name_;
        sequence<unsigned short> start_node_name_;
        sequence<unsigned short> end_node_name_;
        sequence<float> edge_length_;
        sequence<unsigned short> dog_stats_;
        sequence<unsigned short> dog_back_stats_;
        sequence<float> dog_speed_;
        sequence<unsigned short> edge_state_;
        sequence<float> edge_state_1_;
        sequence<unsigned short> edge_state_2_;
        sequence<unsigned short> edge_state_3_;
        sequence<unsigned short> edge_state_4_;
      };
    };
  };
};

module unitree_interfaces {
  module msg {
    module dds_ {
      struct QtEdge_ {
        std_msgs::msg::dds_::String_ seq_;
        graph_msg::msg::dds_::Edge_ edge_;
      };
    };
  };
};
EOF
```

---

## 第四步：使用 idlc 生成 Python 代码

```bash
cd ~/unitree_python/unitree_slam_python/idl

# 生成 QtCommand_
idlc -l py QtCommand_.idl

# 生成 QtNode_（包含 Node_）
idlc -l py QtNode_.idl

# 生成 QtEdge_（包含 Edge_）
idlc -l py QtEdge_.idl
```

生成后会创建以下文件结构：
```
idl/
├── unitree_interfaces/
│   └── msg/
│       └── dds_/
│           ├── __init__.py
│           ├── _QtCommand_.py
│           ├── _QtNode_.py
│           └── _QtEdge_.py
└── graph_msg/
    └── msg/
        └── dds_/
            ├── __init__.py
            ├── _Node_.py
            └── _Edge_.py
```

---

## 第五步：更新 __init__.py 文件

生成后需要更新 `__init__.py` 文件以正确导出：

### 5.1 更新 unitree_interfaces/msg/dds_/__init__.py

```bash
cat > idl/unitree_interfaces/msg/dds_/__init__.py << 'EOF'
from ._QtCommand_ import QtCommand_
from ._QtNode_ import QtNode_
from ._QtEdge_ import QtEdge_

__all__ = ["QtCommand_", "QtNode_", "QtEdge_"]
EOF
```

### 5.2 更新 graph_msg/msg/dds_/__init__.py

```bash
cat > idl/graph_msg/msg/dds_/__init__.py << 'EOF'
from ._Node_ import Node_
from ._Edge_ import Edge_

__all__ = ["Node_", "Edge_"]
EOF
```

---

## 第六步：安装项目依赖

```bash
cd ~/unitree_python

# 安装 unitree_sdk2_python
cd unitree_sdk2_python
pip3 install -e .

# 安装 unitree_slam_python
cd ../unitree_slam_python
pip3 install -e .
```

---

## 第七步：配置网络

```bash
# 查看网络接口
ip addr

# 配置静态 IP（根据实际网卡名称修改）
sudo ip addr add 192.168.123.100/24 dev eth0

# 测试连接
ping 192.168.123.161
```

---

## 第八步：测试运行

### 8.1 测试单个功能

```bash
cd ~/unitree_python/unitree_slam_python

# 测试开始建图
python3 unitree_slam_example/start_mapping.py eth0

# 测试结束建图
python3 unitree_slam_example/end_mapping.py eth0
```

### 8.2 运行完整 Demo

```bash
python3 -m unitree_slam_example.demo_b2 eth0
```

---

## 故障排除

### 问题 1：idlc 找不到

```bash
pip3 install --upgrade cyclonedds
# 或
export PATH=$PATH:~/.local/bin
```

### 问题 2：导入错误

确保在 `unitree_slam_python` 目录下运行，或已正确安装：
```bash
pip3 install -e .
```

### 问题 3：网络连接失败

```bash
# 检查防火墙
sudo ufw status
sudo ufw allow from 192.168.123.0/24

# 检查网络配置
ip route
```

### 问题 4：消息类型不匹配

确保 CycloneDDS 版本一致：
```bash
pip3 show cyclonedds
# 如果版本不对，安装指定版本
pip3 install cyclonedds==0.10.2
```

---

## 快速参考

### 命令代码表

| command | 功能 |
|---------|------|
| 1 | 删除（attribute: 1=节点, 2=边）|
| 2 | 查询（attribute: 1=节点, 2=边）|
| 3 | 开始建图 |
| 4 | 结束建图 |
| 6 | 开始重定位 |
| 7 | 位姿初始化 |
| 8 | 开始导航 |
| 9 | 单点导航 |
| 10 | 多点循环导航(默认) |
| 11 | 多点循环导航(设置) |
| 13 | 暂停导航 |
| 14 | 恢复导航 |
| 15 | 返回起点 |
| 99 | 关闭所有节点 |

### 话题列表

| 话题 | 消息类型 | 用途 |
|------|----------|------|
| rt/qt_command | QtCommand_ | SLAM 命令 |
| rt/qt_notice | String_ | 通知回调 |
| rt/qt_add_node | QtNode_ | 添加节点 |
| rt/qt_add_edge | QtEdge_ | 添加边 |
| rt/lio_sam_ros2/mapping/re_location_odometry | Odometry_ | 里程计 |
