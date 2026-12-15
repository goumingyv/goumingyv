![goumingyv · Robot motion control and embodied AI](assets/banner.svg)

[中文主页](README.md) · [Control](projects/control.md) · [Planning](projects/planner.md) · [Touch](projects/tactile.md) · [Contact](https://github.com/goumingyv/goumingyv/issues/new)

Hi, I’m **goumingyv**. I work on robot motion control and embodied AI. I’m particularly interested in how two arms coordinate, how learned actions become smooth trajectories and how touch can reveal human intent.

<p align="center">
  <img src="https://img.shields.io/badge/Python-152537?style=flat-square&amp;logo=python&amp;logoColor=65DDCE" height="25" alt="Python">
  <img src="https://img.shields.io/badge/ROS_2-152537?style=flat-square&amp;logo=ros&amp;logoColor=65DDCE" height="25" alt="ROS 2">
  <img src="https://img.shields.io/badge/PyTorch-152537?style=flat-square&amp;logo=pytorch&amp;logoColor=65DDCE" height="25" alt="PyTorch">
  <img src="https://img.shields.io/badge/OpenCV-152537?style=flat-square&amp;logo=opencv&amp;logoColor=65DDCE" height="25" alt="OpenCV">
  <img src="https://img.shields.io/badge/NumPy-152537?style=flat-square&amp;logo=numpy&amp;logoColor=65DDCE" height="25" alt="NumPy">
  <img src="https://img.shields.io/badge/Linux-152537?style=flat-square&amp;logo=linux&amp;logoColor=65DDCE" height="25" alt="Linux">
  <img src="https://img.shields.io/badge/Git-152537?style=flat-square&amp;logo=git&amp;logoColor=65DDCE" height="25" alt="Git">
</p>

## Selected work

| [![Whole-body control](assets/control.svg)](projects/control.md) | [![Motion planning](assets/planner.svg)](projects/planner.md) | [![Tactile sensing](assets/tactile.svg)](projects/tactile.md) |
| --- | --- | --- |
| **[Bimanual teleoperation](projects/control.md)** | **[Piper motion planning](projects/planner.md)** | **[Tactile intent prediction](projects/tactile.md)** |
| Coordinate the base, torso and arms to track both hands. | Turn VLA action chunks into continuous trajectories. | Predict the next 200 ms of motion from four tactile arrays. |
| Simulation and deployment. Powered testing pending. | Offline replay of 24 segments. | Initial offline training complete. |

<sub>Illustrations are schematic. Each project links to bilingual notes on the methods and validation.</sub>

## More projects

| Project | Focus |
| --- | --- |
| **Mobile dual-arm platform** | Hardware interfaces, JSON workflows, trajectory execution, three-camera calibration, latency analysis and ROS 2 navigation. |
| **PICO hand retargeting** | Visualize 26 landmarks per hand and map finger flexion and thumb opposition to six channels. Hardware integration is ongoing. |
| **OmniPicker simulation** | Explore how friction and disturbances affect a four-sided grasp in MuJoCo, with three-axis tactile maps and gravity compensation. |
| **Slip experiment manager** | Search trials by recording or object, manage annotations and exports, and restore deleted records. |
| **LanDesk** | AI-assisted remote desktop and file transfer tool tested between two Ubuntu machines over Tailscale. |

## Technical toolkit

| Area | Technologies used in projects |
| --- | --- |
| Kinematics & control | `FK / IK` `Weighted IK` `Jacobian` `SE(3)` `Quaternions` `WBC` `QP` `MPC` `Servo Control` |
| Planning | `B-Spline` `Quintic Polynomial` `Time Parameterization` `Jerk Constraints` `RRT-Connect` `Self-Collision Detection` `OSQP` |
| Embodied AI | `VLA` `Action Chunking` `SG Filter` `EMA` `Imitation Learning` `PyTorch` `Transformer` `CVAE` `ACT` |
| Touch & simulation | `MuJoCo` `URDF` `MJCF` `Contact Modeling` `Gravity Compensation` `Tactile Sensing` `Sensor Fusion` `Intent Prediction` |
| Vision & calibration | `OpenCV` `RGB-D` `YOLO` `ArUco` `ChArUco` `Hand–Eye Calibration` `Camera Calibration` `Time Sync` `Latency Analysis` |
| Teleoperation | `PICO` `WebXR` `XRoboToolkit` `Hand Retargeting` `Modbus TCP` `Robot SDK` `Grippers` |
| Programming | `Python` `NumPy` `SciPy` `Numerical Optimization` `JavaScript` `Bash` `Git` |
| Systems | `ROS 2 Jazzy` `rclpy` `TF2` `DDS` `Linux` `Ubuntu` `ARM64` `SSH` `systemd` `Shared Memory` `Automated Testing` |
| Graphics & networking | `Three.js` `HTML5` `CSS3` `Canvas` `SVG` `Tk` `Pillow` `Socket` `TLS` `Tailscale` `X11` |

<details>
<summary>Team environments and current studies</summary>

- **Team project environments**　`C++` `CMake` `Qt` `CANopen` `Embedded Drivers`
- **Locomotion and deployment studies**　`Microduck` `Reinforcement Learning` `PPO` `ONNX` `RK3566`
- **Simulation tools under study**　`Isaac Sim` `Isaac Lab`
- **Reading and notes**　`π₀.₅` `RTC` `Flow Matching` `Diffusion Policy` `DDPM` `DAgger`

</details>

## GitHub activity

![Public repositories and year of contributions](https://raw.githubusercontent.com/goumingyv/goumingyv/activity/activity.svg)

<details>
<summary>Creative coding · Riding the sea breeze</summary>

A cycling pelican in SVG and JavaScript. The crank angle sets the pedal positions, then a two-link leg model solves for each knee.

![Animated preview of a cycling pelican](assets/pelican.gif)

</details>

Interested in motion control, tactile sensing or embodied AI? [Start a conversation on GitHub](https://github.com/goumingyv/goumingyv/issues/new).
