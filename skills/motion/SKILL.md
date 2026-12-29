---
name: motion
description: "为 React、Vue 或原生网页选择 Motion 动画、过渡、手势和布局效果。"
---

# 用 Motion 实现网页动画与手势反馈

1. 根据现有项目的依赖和版本确认使用 motion、motion/react、motion-v 或已有的 framer-motion。先明确触发事件和进入、退出、中断、重入的状态。确认当前 API 后再改代码。
2. 为核心物体设定位置与透明度的关键帧。弹簧用于拖动回弹，定时曲线用于信息提示。减少重复布局测量，卸载组件时清理监听和动画。给 prefers-reduced-motion 提供弱动效方案。
3. 在触屏、键盘和鼠标输入下复核快速切换、焦点、滚动与窗口缩放。记录改动的组件与验证方式。若没有项目，给出状态表、时长建议和最小示例。

## 参考项目

[上游入口](https://github.com/motiondivision/ai-kit/tree/293de53a125d2f1626a5a315fe33d99b0b5349a6)。这是独立编写的精简流程。原项目的脚本、样例和服务需另行取得。
