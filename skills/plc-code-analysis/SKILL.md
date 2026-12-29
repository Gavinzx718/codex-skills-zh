---
name: plc-code-analysis
description: 离线讲解用户粘贴或从西门子 TIA Portal 导出的 PLC 逻辑。适合解释 SCL / ST、LAD / FBD、SimaticML、SIMATIC SD 中某个输出何时成立、相关变量和执行次序。支持按 totally-integrated-claude 名称点选。
license: MIT
metadata:
  repository: Czarnak/totally-integrated-claude
  scope: offline-export-explanation
---

# 读懂导出的 PLC 程序

这是 totally-integrated-claude 中 PLC 分析技能的本地教学版。只处理用户提供的代码、导出文件或图示，不连接 PLC、写入控制器、修改项目、执行附件或发出控制命令。

1. 找到用户关心的输出、赋值位置及所属程序块。对 XML、梯形图、功能块和多文件导出，参阅 [导出格式与定位](references/input-formats.md)。解析 XML 时禁用外部实体与网络访问。截图中模糊的符号标注为待确认。
2. 沿本次扫描的执行顺序，追溯读写位置、布尔条件、分支、定时器、边沿和保持状态。查找同一变量的后续赋值和可能未运行的调用路径。指出哪些变量来自上一次扫描、哪些只能靠外部声明确定。
3. 先用一句话回答“什么情况下程序把输出置位”。接着按需给出变量表、逻辑式或简短真值表，并标明来自哪一行、哪个网络或图中哪条支路。不要把变量名推测当成实际接线或现场状态。
4. 代码片段只能说明该处逻辑。缺少调用链、I/O 映射、设备反馈或实测时，说明结论边界。区分输出位成立与电机实际动作，不能据此给出现场安全保证。
