#!/usr/bin/env python3
from setuptools import setup, find_packages

setup(
    name="unitree_slam_python",
    version="1.0.0",
    description="Unitree SLAM Python",
    author="Unitree",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "cyclonedds>=0.10.0",
    ],
    entry_points={
        "console_scripts": [
            "slam-demo=unitree_slam_example.demo_b2:main",
        ],
    },
)
