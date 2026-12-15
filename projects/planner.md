[← 中文主页](../README.md) · [English home](../README.en.md)

# Piper 机械臂的 VLA 动作规划
### Smoothing action chunks for a robot arm

<img src="../assets/planner.svg" width="420" alt="离散动作与连续轨迹示意 / Schematic of samples and a smooth reference">

**模型每次给出一小段动作。下一段到达时，怎样避免机械臂突然改变速度？**

回放从同一初始位置出发。切换动作段时，规划器继承上一段的位置、速度、加速度和加加速度（jerk）。这样可以单独观察段间衔接，避免每次重新读入反馈掩盖不连续。

| 阶段 | 关注的问题 |
| --- | --- |
| 原始动作与 SG 滤波 | 比较输入和滤波结果。当前三点二阶配置几乎原样保留了输入。 |
| B 样条 | 为离散动作构造连续参考轨迹，检查段首和段尾的衔接。 |
| Jerk MPC | 在运动约束下跟踪参考轨迹，并与指数移动平均（EMA）在同一时间轴上比较。 |

**验证范围**　24 段数据，共 6,137 个模型动作采样点。200 Hz 指离线规划采样频率。图为方法示意，实机跟踪精度与任务成功率待验证。

---

**How can a robot switch action chunks without a sudden change in velocity?** Each new chunk inherits position, velocity, acceleration and jerk from the previous plan. This makes discontinuities visible in replay without resetting the planner to recorded feedback at each boundary.

The three-sample quadratic Savitzky–Golay filter left the input almost unchanged. A B-spline provided the continuous reference for jerk-constrained model predictive control. The replay compares each stage against an exponential moving average on the same timeline.

**Validation** covers 6,137 model samples across 24 recorded segments. The offline planner sampled at 200 Hz. Hardware tracking accuracy and task success remain open questions. The plot is illustrative.
