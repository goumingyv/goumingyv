[← 中文主页](../README.md) · [English home](../README.en.md)

# 穿戴式外肢体的触觉意图预测
### Predicting motion intent from distributed touch

<img src="../assets/tactile.svg" width="420" alt="触觉阵列与预测轨迹示意 / Schematic tactile arrays and motion forecast">

**当人和机器人共同握住一根杆时，接触力的变化能否提前反映人想往哪里移动？**

离线原型把这个问题转化为短时速度预测。输入包括四片触觉阵列的近期读数和机械臂状态。每片阵列有 77 个三轴测点，保留传感器位置和采样时序。图中点阵为示意排布。

模型借鉴 ACT 的动作查询和 CVAE 结构，用 Transformer 解码未来 10 步的末端线速度与角速度。每步 20 毫秒，覆盖未来 200 毫秒。把只使用机械臂状态的模型作为对照，可以检查加入触觉后预测是否改变。

**验证范围**　完成首轮离线训练。训练、验证与测试窗口来自同一录次的不同时间段。跨录次、跨使用者泛化和在线辅助效果仍需独立实验。

---

**Can changes in contact force predict where a person intends to move a shared rod?** The prototype combines recent readings from four tactile arrays, each with 77 three-axis sensing points, with robot state.

An ACT-inspired model uses a conditional variational autoencoder and Transformer action queries to predict ten steps of end-effector linear and angular velocity. Each step covers 20 ms. A state-only baseline helps isolate the contribution of touch.

**Validation** uses time-separated splits from a single recording. Generalization to new sessions and users, as well as online assistance, still needs testing. The array layout and forecast are schematic.
