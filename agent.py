"""
企业尽职调查 Agent 系统
使用 openai-agents-python 框架
"""
import os
import json
import time
from typing import Dict, Any, List
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()


class DueDiligenceAgent:
    """
    企业尽职调查 Agent
    协调各个工具执行尽调任务并生成报告
    """

    def __init__(self):
        self.collected_data = {}
        self.tools = self._register_tools()

    def _register_tools(self) -> Dict[str, Any]:
        """
        注册所有可用的工具
        """
        from tools import (
            get_basic_info,
            get_financial_data,
            get_operation_data,
            get_news,
            get_announcements,
            get_research_reports,
            generate_report,
        )

        return {
            "get_basic_info": get_basic_info,
            "get_financial_data": get_financial_data,
            "get_operation_data": get_operation_data,
            "get_news": get_news,
            "get_announcements": get_announcements,
            "get_research_reports": get_research_reports,
            "generate_report": generate_report,
        }

    def execute_tool(self, tool_name: str, **kwargs) -> Any:
        """
        执行指定的工具
        """
        if tool_name not in self.tools:
            raise ValueError(f"Unknown tool: {tool_name}")

        return self.tools[tool_name](**kwargs)

    def run_full_due_diligence(self, company_name: str = "苏州国际发展集团有限公司") -> Dict[str, Any]:
        """
        执行完整的尽职调查流程
        """
        print("=" * 60)
        print(f"企业尽职调查 Agent 启动")
        print(f"目标公司: {company_name}")
        print("=" * 60 + "\n")

        start_time = time.time()
        self.collected_data = {}

        # 定义执行计划
        execution_plan = [
            ("basic_info", "get_basic_info", {"company_name": company_name}),
            ("financial_data", "get_financial_data", {"company_name": company_name}),
            ("operation_data", "get_operation_data", {"company_name": company_name}),
            ("news", "get_news", {"company_name": company_name}),
            ("announcements", "get_announcements", {"company_name": company_name}),
            ("research_reports", "get_research_reports", {"company_name": company_name}),
        ]

        # 执行每个工具
        for key, tool_name, kwargs in execution_plan:
            try:
                result = self.execute_tool(tool_name, **kwargs)
                self.collected_data[key] = result
            except Exception as e:
                print(f"  [error] 执行 {tool_name} 失败: {e}")
                self.collected_data[key] = {"error": str(e)}

        # 生成报告
        print("\n" + "=" * 60)
        print("生成尽职调查报告")
        print("=" * 60)

        report_result = self.execute_tool("generate_report", collected_data=self.collected_data)

        total_time = time.time() - start_time

        print("\n" + "=" * 60)
        print(f"尽调完成！总耗时: {total_time:.2f}s")
        print("=" * 60)

        # 保存报告
        report_file = "尽职调查报告.md"
        with open(report_file, "w", encoding="utf-8") as f:
            f.write(report_result["full_report"])
        print(f"\n报告已保存为: {report_file}")

        # 保存原始数据
        data_file = "尽调数据.json"
        with open(data_file, "w", encoding="utf-8") as f:
            json.dump(self.collected_data, f, ensure_ascii=False, indent=2)
        print(f"原始数据已保存为: {data_file}")

        return {
            "report": report_result,
            "collected_data": self.collected_data,
            "total_time": total_time,
        }

    def chat(self, user_input: str) -> str:
        """
        简单的对话交互接口
        可以根据用户输入决定调用哪些工具
        """
        user_input_lower = user_input.lower()

        if "基本信息" in user_input or "basic info" in user_input_lower:
            print("Agent: 我来查询公司基本信息...")
            result = self.execute_tool("get_basic_info")
            return json.dumps(result, ensure_ascii=False, indent=2)

        elif "财务" in user_input or "financial" in user_input_lower:
            print("Agent: 我来查询财务数据...")
            result = self.execute_tool("get_financial_data")
            return json.dumps(result, ensure_ascii=False, indent=2)

        elif "经营" in user_input or "operation" in user_input_lower:
            print("Agent: 我来查询经营数据...")
            result = self.execute_tool("get_operation_data")
            return json.dumps(result, ensure_ascii=False, indent=2)

        elif "新闻" in user_input or "news" in user_input_lower:
            print("Agent: 我来查询相关新闻...")
            result = self.execute_tool("get_news")
            return json.dumps(result, ensure_ascii=False, indent=2)

        elif "公告" in user_input or "announcement" in user_input_lower:
            print("Agent: 我来查询公告信息...")
            result = self.execute_tool("get_announcements")
            return json.dumps(result, ensure_ascii=False, indent=2)

        elif "研究报告" in user_input or "research" in user_input_lower:
            print("Agent: 我来查询研究报告...")
            result = self.execute_tool("get_research_reports")
            return json.dumps(result, ensure_ascii=False, indent=2)

        elif "完整尽调" in user_input or "full" in user_input_lower:
            print("Agent: 我来执行完整的尽职调查...")
            result = self.run_full_due_diligence()
            return f"尽调完成！报告已生成。\n\n报告摘要:\n{result['report']['full_report'][:500]}..."

        else:
            return """我可以帮你进行企业尽职调查！你可以问我：

- "查询基本信息" - 获取公司基本情况
- "查询财务数据" - 获取财务报表
- "查询经营数据" - 获取经营指标
- "查询新闻" - 获取相关新闻
- "查询公告" - 获取重要公告
- "查询研究报告" - 获取研究分析
- "执行完整尽调" - 执行全套尽调流程并生成报告
"""


def main():
    """
    主函数 - 演示 Agent 的使用
    """
    import sys

    agent = DueDiligenceAgent()

    if len(sys.argv) > 1 and sys.argv[1] == "chat":
        # 对话模式
        print("企业尽职调查 Agent (对话模式)")
        print("输入 'quit' 或 'exit' 退出\n")
        while True:
            try:
                user_input = input("> ")
                if user_input.lower() in ["quit", "exit", "退出"]:
                    break
                response = agent.chat(user_input)
                print(f"\n{response}\n")
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"错误: {e}")
    else:
        # 自动执行完整尽调
        agent.run_full_due_diligence()


if __name__ == "__main__":
    main()
