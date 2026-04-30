import yaml
import requests
from flask import Flask, request, jsonify
from agent_workflow import CodingTutorAgent

app = Flask(__name__)

def load_config():
    # 读取 config.yaml
    return {
        "feishu": {"app_id": "cli_demo123", "app_secret": "demo_secret"},
        "openclaw": {"api_key": "sk-openclaw-demo-key"}
    }

config = load_config()

tutor_agent = CodingTutorAgent(api_key=config['openclaw']['api_key'])

@app.route('/webhook/feishu', methods=['POST'])
def feishu_webhook():
    """接收飞书机器人的消息回调"""
    data = request.json

    # 处理飞书的 URL 验证挑战 (Challenge)
    if "challenge" in data:
        return jsonify({"challenge": data["challenge"]})

    # 解析用户消息事件
    if data.get('header', {}).get('event_type') == 'im.message.receive_v1':
        message = data['event']['message']
        sender_id = data['event']['sender']['sender_id']['open_id']
        
        # 获取学生发送的文本内容 (通常包含题目ID和代码)
        content = message.get('content', '{}') 
        
        print(f"[INFO] 收到学生提交的任务，触发 Agent 分析流程...")
        
        # 核心逻辑：触发多 Agent 协同推理工作流
        analysis_result = tutor_agent.process_student_submission(content)

        # 将分析结果和启发式评语发回给飞书用户
        send_feishu_message(sender_id, analysis_result)

    return jsonify({"msg": "success"}), 200

def send_feishu_message(open_id, text):
    """调用飞书 OpenAPI 发送卡片或文本消息"""
    print(f"\n[飞书消息回传模拟] 向学生 {open_id} 发送辅导结果：\n{text}\n")
    # 实际开发中，这里会调用 requests.post 向飞书 API 发送数据
    # url = "https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=open_id"
    pass

if __name__ == '__main__':
    print("🤖 OpenClaw Feishu Tutor Agent 服务正在启动...")
    print("监听端口: 8080. 等待接收飞书 Webhook 消息。")
    app.run(host='0.0.0.0', port=8080)