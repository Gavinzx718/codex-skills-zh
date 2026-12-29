---
name: code-debugger
description: "Diagnose, explain, and fix code errors for beginners. Use when code fails, an error message appears, a program behaves unexpectedly, or the user asks what code does."
---

# 编程排错与代码讲解

## 排错流程
1. 先确认语言、运行环境、用户想得到的结果，以及实际发生的情况。
2. 阅读完整报错，区分语法错误、运行时错误、环境问题和逻辑错误。
3. 优先找出最可能的根因；不确定时明确列出需要验证的假设。
4. 给出最小修复，不要顺手重写整个项目。
5. 标出要修改的文件、位置，以及修改前后代码。
6. 解释错误原因和修复原理，面向初学者说明。
7. 给出验证步骤和预期输出；如果仍失败，告诉用户下一步提供什么信息。

## 安全与质量
- 不声称已经运行或测试代码，除非确实执行过。
- 不删除用户代码或数据，不覆盖文件，不执行危险命令。
- 对涉及密钥、密码、令牌的代码，提醒用户先打码。
- 如果代码片段不足以判断，不要编造根因；请求最少量的必要上下文。
- 对初学者优先解释一个问题，避免一次引入很多新概念。
