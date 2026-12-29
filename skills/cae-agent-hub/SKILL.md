---
name: cae-agent-hub
description: 根据 Cai-aa/CAE-Agent-Hub 整理机械仿真工况，规划有限元分析、检查求解日志和结果，解释支架受力、网格收敛、接触、模态、热应力及多体运动。适合机械课设以及 Abaqus、Ansys Mechanical、CalculiX、Adams 和 COMSOL 的离线资料解读。
license: MIT
metadata:
  repository: Cai-aa/CAE-Agent-Hub
  scope: mechanical-reference
---

# 机械仿真与结果核验

从 [资料索引](references/index.md) 选与任务相关的条目。这里收录常规机械分析参考文档。条目中的求解器、MCP 接口名和脚本调用是上游示例，不能据此假定本机已安装、获得许可或已求解。

## 按任务选资料

- 问电机支架能否承载时，先用 [通用有限元清单](references/fea-structural.md) 或 [静力分析](references/abaqus-static-analysis.md)。按真实安装方式标出螺栓面、接触、载荷及力臂，写清载荷如何传至支承。安装孔全固定是简化假设，可能影响孔边峰值。
- 问电机运转时会不会共振时，用 [模态复核](references/calculix-modal-analysis.md)。确认密度、装配质量和约束，区分振型显示比例与实际位移。转速除以 60 得到基频，相关谐波及激励来源另列。提取固有频率不足以给出响应幅值。
- 收到求解输出时，按 [Mechanical 结果检查](references/ansys-acceptance.md)、[Abaqus ODB](references/abaqus-odb.md) 或 [CalculiX](references/calculix-fem.md) 对照用户提供的文件。记录分析步、单位、坐标系、选区和对应测点。

## 报告边界

先分清需要方案、输入文件还是已求解的结论。缺少尺寸、材料或载荷时，保留未确定的参数或明确示例假设。资料中的默认阈值不可直接当成项目验收标准。

对静力结果核对各方向合力与力矩平衡，用至少两档网格比较同一位置的位移或区域应力。尖角、固定边及点载荷下的局部峰值要单独标出。对比改型时保持工况一致，说明网格、材料、接触或约束的变化。

仅有图片或脚本时，给出可执行的建模和验证清单，明确哪些量尚未验证。实际求解需可用且获授权的求解器，保留原始工程，在独立工作副本中操作。结论引用可复核文件和数值，区分手算、示例、已完成求解与工程验收。
