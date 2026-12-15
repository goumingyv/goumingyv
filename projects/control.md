[← 中文主页](../README.md) · [English home](../README.en.md)

# 双臂全身控制与 PICO 遥操作
### Whole-body control for bimanual teleoperation

<img src="../assets/control.svg" width="420" alt="双臂协同运动示意 / Schematic of coordinated motion">

**当双手的目标超出单臂舒适范围时，底盘和腰部应该动多少？**

交互仿真把双手目标放在同一个世界坐标系中。可以锁定某个部位，也可以调高它的运动代价，观察同一个目标如何产生不同的全身姿态。比如左手向前伸、右手留在原位时，底盘前移会同时带动两只手，右臂需要补偿这段位移。

- **规划**　用加权逆运动学求解目标姿态，检查路径上的自碰撞。当直达路径受阻时，用 RRT-Connect 搜索中间路点。
- **跟踪**　用二次规划（QP）处理关节位置、速度和加速度约束。PICO 输入提供双手运动参考。
- **验证**　交互仿真可回放规划过程。另有只读模式，将实机反馈与虚拟运动对照。真机软件已部署并完成隔离测试，带动力运行尚待验收。

---

**When should the base and torso help the arms?** If the left hand reaches forward while the right stays fixed, a moving base shifts both hands. The right arm must compensate. The simulator lets me change the cost of moving each body segment and compare solutions for the same pair of targets.

Weighted inverse kinematics produces a goal configuration. The planner checks the path for self-collisions and can use RRT-Connect to find a detour. A quadratic program constrains joint position, velocity and acceleration during tracking. PICO provides the hand references.

**Validation** covers interactive simulation, read-only comparison with hardware feedback, software deployment and isolated tests. Powered operation is pending. The illustration is schematic.
