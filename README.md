![goumingyv · 机器人运动控制与具身智能](assets/banner.svg)

<p align="center"><a href="README.en.md">English</a>　·　<a href="projects/control.md">双臂控制</a>　·　<a href="projects/planner.md">动作规划</a>　·　<a href="projects/tactile.md">触觉感知</a>　·　<a href="https://github.com/goumingyv/goumingyv/issues/new">交流</a></p>

你好，我是 **goumingyv**。我关注机器人运动控制与具身智能，尤其喜欢研究双臂如何协调运动、模型生成的动作如何平滑衔接，以及机器人如何从接触力读懂人的运动意图。

<p align="center">
  <img src="https://img.shields.io/badge/Python-152537?style=flat-square&amp;logo=python&amp;logoColor=65DDCE" height="25" alt="Python">
  <img src="https://img.shields.io/badge/ROS_2-152537?style=flat-square&amp;logo=ros&amp;logoColor=65DDCE" height="25" alt="ROS 2">
  <img src="https://img.shields.io/badge/PyTorch-152537?style=flat-square&amp;logo=pytorch&amp;logoColor=65DDCE" height="25" alt="PyTorch">
  <img src="https://img.shields.io/badge/OpenCV-152537?style=flat-square&amp;logo=opencv&amp;logoColor=65DDCE" height="25" alt="OpenCV">
  <img src="https://img.shields.io/badge/NumPy-152537?style=flat-square&amp;logo=numpy&amp;logoColor=65DDCE" height="25" alt="NumPy">
  <img src="https://img.shields.io/badge/Linux-152537?style=flat-square&amp;logo=linux&amp;logoColor=65DDCE" height="25" alt="Linux">
  <img src="https://img.shields.io/badge/Git-152537?style=flat-square&amp;logo=git&amp;logoColor=65DDCE" height="25" alt="Git">
</p>

## 代表项目 · Selected work

| [![全身控制示意图](assets/control.svg)](projects/control.md) | [![动作平滑示意图](assets/planner.svg)](projects/planner.md) | [![触觉预测示意图](assets/tactile.svg)](projects/tactile.md) |
| --- | --- | --- |
| **[双臂全身控制与遥操作](projects/control.md)** | **[Piper 机械臂动作规划](projects/planner.md)** | **[外肢体触觉意图预测](projects/tactile.md)** |
| 让底盘、腰部与双臂分担动作，追踪双手目标。 | 将 VLA 分段动作转成连续轨迹，对照不同平滑方法。 | 利用四片触觉阵列，预测未来 200 毫秒的末端运动。 |
| `WBC` `QP` `MuJoCo` | `VLA` `B-Spline` `MPC` | `ACT` `CVAE` `PyTorch` |
| 仿真与部署，待带动力验收 | 24 段数据离线回放 | 已完成首轮离线训练 |

<sub>点击项目阅读中英文技术笔记。上图均为原理示意，项目说明中列出了验证范围。</sub>

## 工程项目 · More projects

| 项目 | 主要内容 |
| --- | --- |
| **移动双臂机器人控制平台** | 从硬件接口、JSON 任务编排到轨迹执行，梳理三相机手眼标定、相机延迟诊断、ROS 2 导航可视化与整机联调。 |
| **PICO 手部追踪与灵巧手映射** | 可视化每只手的 26 个关节点，将手指弯曲和拇指对掌映射到灵巧手的六个通道。实体手仍在联调。 |
| **OmniPicker 触觉仿真** | 在 MuJoCo 中模拟四面夹杆，调整摩擦和外部扰动，观察重力补偿拖动时的三轴接触力分布。 |
| **滑移实验数据采集系统** | 按物体或录次检索实验数据，管理标注与导出文件，支持误删恢复。 |
| **联屏 LanDesk** | 远程桌面、键鼠操作和双向文件传输。使用 AI 辅助开发，已在两台 Ubuntu 设备上通过 Tailscale 验证。 |

## 技能树 · Technical toolkit

<!-- toolkit -->
| 方向 | 项目中用到的技术 |
| --- | --- |
| 运动学与控制 | `FK / IK` `Weighted IK` `Jacobian` `SE(3)` `Quaternions` `WBC` `QP` `MPC` `Servo Control` |
| 路径与轨迹规划 | `B-Spline` `Quintic Polynomial` `Time Parameterization` `Jerk Constraints` `RRT-Connect` `Self-Collision Detection` `OSQP` |
| 具身智能 | `VLA` `Action Chunking` `SG Filter` `EMA` `Imitation Learning` `PyTorch` `Transformer` `CVAE` `ACT` |
| 触觉与仿真 | `MuJoCo` `URDF` `MJCF` `Contact Modeling` `Gravity Compensation` `Tactile Sensing` `Sensor Fusion` `Intent Prediction` |
| 视觉与标定 | `OpenCV` `RGB-D` `YOLO` `ArUco` `ChArUco` `Hand–Eye Calibration` `Camera Calibration` `Time Sync` `Latency Analysis` |
| 遥操作与硬件 | `PICO` `WebXR` `XRoboToolkit` `Hand Retargeting` `Modbus TCP` `Robot SDK` `Grippers` |
| 编程与计算 | `Python` `NumPy` `SciPy` `Numerical Optimization` `JavaScript` `Bash` `Git` |
| 系统与部署 | `ROS 2 Jazzy` `rclpy` `TF2` `DDS` `Linux` `Ubuntu` `ARM64` `SSH` `systemd` `Shared Memory` `Automated Testing` |
| 可视化与网络 | `Three.js` `HTML5` `CSS3` `Canvas` `SVG` `Tk` `Pillow` `Socket` `TLS` `Tailscale` `X11` |
<!-- /toolkit -->

<details>
<summary>团队工程环境与在学方向 · Currently learning</summary>

- **团队工程环境**　`C++` `CMake` `Qt` `CANopen` `Embedded Drivers`
- **步态与部署调研**　`Microduck` `Reinforcement Learning` `PPO` `ONNX` `RK3566`
- **仿真平台探索**　`Isaac Sim` `Isaac Lab`
- **论文与学习笔记**　`π₀.₅` `RTC` `Flow Matching` `Diffusion Policy` `DDPM` `DAgger`

</details>

## GitHub 动态 · Activity

![公开仓库与过去一年的贡献日历](https://raw.githubusercontent.com/goumingyv/goumingyv/activity/activity.svg)

<details>
<summary>创意实验 · 乘着海风</summary>

用 SVG 和 JavaScript 画了一只骑车的鹈鹕。根据脚踏板的角度求出膝关节位置，让双腿跟着曲柄转动。

![鹈鹕骑自行车的动画预览](assets/pelican.gif)

</details>

**欢迎交流**　如果你也在研究机器人运动控制、触觉感知或具身智能，可以[在 GitHub 留言](https://github.com/goumingyv/goumingyv/issues/new)。
