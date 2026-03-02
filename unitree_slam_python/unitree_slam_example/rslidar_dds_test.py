#!/usr/bin/env python3
import sys
import time
from unitree_sdk2py.core.channel import ChannelSubscriber, ChannelFactoryInitialize
from unitree_sdk2py.idl.sensor_msgs.msg.dds_ import PointCloud2_

TOPIC = "rt/rslidar_points"


def lidar_handler(msg: PointCloud2_):
    """激光雷达数据回调"""
    print(f"sec:{msg.header_.stamp_.sec_}  nanosec:{msg.header_.stamp_.nanosec_}")


def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} networkInterface")
        sys.exit(-1)
    
    ChannelFactoryInitialize(0, sys.argv[1])
    sub_lidar = ChannelSubscriber(TOPIC, PointCloud2_)
    sub_lidar.Init(lidar_handler, 10)
    
    print(f"订阅话题: {TOPIC}")
    print("等待激光雷达数据...")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n程序退出")


if __name__ == "__main__":
    main()
