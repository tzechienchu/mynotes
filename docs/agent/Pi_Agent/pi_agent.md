# Pi Agent 🌐 🎬 💾 📚 📑 🔬

### UniPi for Pi Agent

[UniPi](https://www.npmjs.com/package/@pi-unipi/unipi)

Extensions that make the Pi coding agent finish long work, remember it and show it.

---

### Pi Agent 101｜02｜Message Flow

[Pi Agent 101｜02｜Message Flow](https://llm101.ai/pi-agent-101-message-flow/)

接下来，session 里可能会出现很多事实：用户目标、模型分析、read 工具返回的文件内容、bash 工具返回的测试失败输出、edit 工具产生的 diff、压缩摘要、分支摘要、扩展插入的状态消息。

这些事实都需要被记录。否则你之后没法复盘，也没法恢复 session。

但模型下一轮不一定要看到所有事实的原始形态。它可能只需要看到目标、最近的测试输出、相关文件片段和一段压缩摘要。换句话说：session 保存完整事实，context builder 决定模型这一轮能看到什么。

看一个 agent 框架时，可以先问三个问题：它内部保存的事实是不是比 provider message 更丰富？它有没有明确的 context builder，把 session facts 转成 model view？它有没有区分 UI 事件、审计事件和模型消息？

所以这篇文章的重点不是消息类型，而是投影关系：session 保存事实，context builder 选择模型视图，UI/导出负责解释过程。

---

### Pi Agent 101｜01｜Agent Runtime

[Pi Agent 101｜01｜Agent Runtime](https://llm101.ai/pi-agent-101-agent-runtime/)

看一個agent 產品時，不要只問「它用哪個模型」。更關鍵的問題是：使用者輸入進入哪裡，模型輸出在哪裡被執行，工具結果在哪裡回填，session 在哪裡持久化，UI 訂閱的是最終文字還是運行事件，會話切換時舊狀態會不會洩漏。

---

### Build a coding agent harness from an empty loop

💾[Build a coding agent harness from an empty loop](https://github.com/TejasQ/harness-workshop)

---

### Armin's personal Pi Coding Agent package

💾[Pi Coding Agent package](https://github.com/mitsuhiko/agent-stuff)

Armin's personal Pi Coding Agent package: reusable skills, extensions, prompt commands, themes, and a few supporting utilities that I use across projects.

---

### Pi Coding Agent Guide

🌐[Pi Coding Agent Guide](https://nicrow.com/tool-introduction/pi-coding-agent-guide/)

---

### pcode, pi agent like use python

💾[pcode](https://github.com/aweis89/pcode)

---

🌐[pcode news](https://www.reddit.com/r/PiCodingAgent/comments/1x18j8y/i_built_a_piinspired_coding_agent_with_more_built/)

---

### Inkling 2 Mini Pi adapter: One-hour Terminal-Bench results

🌐[Inkling 2 Mini Pi adapter: One-hour Terminal-Bench results](https://kingy.ai/blog/inkling-2-mini-pi-adapted/)

The November 30 release from Hugging Face’s Harness Hub, Inkling-2-Mini-pi-adapted, is a small set of additional weights trained for the pi coding agent. It is designed to make the existing model more economical with tool calls and generated text while working through a task. That matters when an agent has a deadline, a limited number of steps or a slow local machine.

---

<!-- ### Blueprint

💾[Blueprint](https://github.com/owainlewis/blueprint)

--- -->

### Pi Extensions

💾[Pi Extensions](https://github.com/owainlewis/pi-extensions)

---

### Flow for Pi

💾[Flow for Pi](https://github.com/owainlewis/pi-dynamic-workflows)

---

### Pi Coding Agent (Full Course)

💾[Pi Coding Agent (Full Course)](https://github.com/owainlewis/youtube-tutorials/tree/main/tutorials/pi-coding-agent-guide)

---

### PI Architecture EXPLAINED | Agent Loop, Tools, TUI and More

[PI Architecture EXPLAINED | Agent Loop, Tools, TUI and More](https://www.youtube.com/watch?v=gTeujlv8qK0&list=PLR2xX098SBbE&index=15)

---