import time

class CodingTutorAgent:
    """基于 OpenClaw 的信奥代码审查与教学 Agent 协作群"""
    
    def __init__(self, api_key):
        self.api_key = api_key

    def _intent_recognition_agent(self, text_content):
        """Agent A: 意图识别与参数提取"""
        print("  -> [Agent A] 正在解析语言类型与提取源码...")
        time.sleep(0.5)
        # 模拟提取出 C++ 代码
        return {"language": "cpp", "code_snippet": text_content, "problem_id": "P1001"}

    def _sandbox_execution_agent(self, code_data):
        """Agent B: 沙盒执行与报错捕获"""
        print("  -> [Agent B] 将代码放入沙盒环境中执行 Test Cases...")
        time.sleep(0.5)
        # 模拟捕获到越界错误 (Segmentation Fault)
        return {
            "status": "Runtime Error",
            "stderr": "Segmentation fault (core dumped)",
            "stdout": ""
        }

    def _chain_of_thought_teaching_agent(self, code_data, exec_result):
        """Agent C: 长链推理与启发式教学生成"""
        print("  -> [Agent C] 结合报错日志进行长链推理，生成启发式评语...")
        time.sleep(1)
        
        if exec_result["status"] == "Runtime Error":
            feedback = (
                "哎呀，你的程序在运行时崩溃啦 (Runtime Error)。\n"
                "🔍 **Agent 诊断分析**：\n"
                "我检查了你的代码，发现问题出在数组越界上。想一想，如果你定义了一个大小为 10 的数组，"
                "当你尝试访问第 11 个元素时会发生什么呢？\n"
                "💡 **修改建议**：去检查一下你的 `for` 循环，看看循环变量 `i` 是不是大于了数组的最大长度？试试看把 `<=` 改成 `<` 吧！"
            )
            return feedback
        return "代码运行完美通过，继续保持！"

    def process_student_submission(self, raw_content):
        """主控调度流：协调三个 Agent 工作"""
        # 1. 意图识别
        parsed_data = self._intent_recognition_agent(raw_content)
        
        # 2. 代码执行
        execution_result = self._sandbox_execution_agent(parsed_data)
        
        # 3. 分析与教学反馈
        final_feedback = self._chain_of_thought_teaching_agent(parsed_data, execution_result)
        
        return final_feedback