# 🤖 OpenClaw Feishu Tutor Agent (信奥教学辅导智能体)

基于 OpenClaw 框架和飞书开放平台构建的自动化代码审查与教学辅导 Agent。旨在为 C++ 和 Python 编程教学提供智能化的作业批改与学情反馈。

## 🌟 核心特性 (Features)

- **多 Agent 协作**: 拆分意图识别、代码沙盒执行、启发式教学分析三个子 Agent 协同工作。
- **长链推理 (Chain of Thought)**: 针对学生代码中的逻辑 Bug，AI 不仅指出错误，还能根据小学生的认知水平生成循序渐进的启发式讲解。
- **飞书无缝集成**: 学生在飞书群内直接发送代码片段，机器人自动响应分析结果，实现闭环体验。

## 💡 核心逻辑流 (Workflow)

1. **消息监听**: 飞书机器人 Webhook 接收学生发送的 `[题目ID] + [源代码]`。
2. **意图解析**: Agent A 判断语言类型 (C++ / Python) 并提取关键逻辑。
3. **沙盒测试**: Agent B 将代码送入隔离环境，使用预设的 Test Cases 进行运行，捕获 stdout 和 stderr。
4. **长链推理与教学生成**: 
   - 如果 AC (Accepted)，回复鼓励语。
   - 如果 WA/TLE/MLE，Agent C (基于 OpenClaw 驱动的大模型) 分析错误原因，生成“通俗易懂、带有引导性质”的评语。
5. **消息回传**: 通过飞书 OpenAPI 发送卡片消息给对应学生。

## 🛠️ 技术栈
- **核心调度**: OpenClaw
- **通信接口**: Feishu OpenAPI
- **开发语言**: Python 3.10+

## 🚀 快速开始 (Quick Start)

```bash
# 1. 克隆项目
git clone [https://github.com/chillbrown/openclaw-feishu-tutor-agent.git](https://github.com/chillbrown/openclaw-feishu-tutor-agent.git)

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置环境变量
# 在 config.yaml 中填入你的 FEISHU_APP_ID, FEISHU_APP_SECRET 和 OPENCLAW_API_KEY

# 4. 启动服务
python main.py