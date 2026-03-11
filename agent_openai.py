"""
企业尽职调查 Agent (OpenAI Agents 风格)
演示如何使用 function calling 模式
"""
import os
import json
import time
from typing import Dict, Any, List, Optional
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Tool:
    """工具定义"""
    name: str
    description: str
    parameters: Dict[str, Any]
    handler: callable


class OpenAIStyleAgent:
    """
    模拟 OpenAI Agents 框架的 Agent
    使用 function calling 风格的工具调用
    """

    def __init__(self):
        self.collected_data: Dict[str, Any] = {}
        self.tools: List[Tool] = []
        self._register_tools()

    def _register_tools(self):
        """注册所有工具"""
        from tools import (
            get_basic_info,
            get_financial_data,
            get_operation_data,
            get_news,
            get_announcements,
            get_research_reports,
            generate_report,
        )

        self.tools = [
            Tool(
                name="get_basic_info",
                description="获取公司基本信息，包括公司名称、注册资本、成立时间、主营业务、股权结构等",
                parameters={
                    "type": "object",
                    "properties": {
                        "company_name": {
                            "type": "string",
                            "description": "公司名称，默认为'苏州国际发展集团有限公司'",
                        }
                    },
                    "required": [],
                },
                handler=get_basic_info,
            ),
            Tool(
                name="get_financial_data",
                description="获取公司财务数据，包括资产负债表、利润表、现金流量表的三年历史数据",
                parameters={
                    "type": "object",
                    "properties": {
                        "company_name": {
                            "type": "string",
                            "description": "公司名称",
                        }
                    },
                    "required": [],
                },
                handler=get_financial_data,
            ),
            Tool(
                name="get_operation_data",
                description="获取公司经营数据，包括营收、净利润、资产规模、负债率、盈利能力指标等",
                parameters={
                    "type": "object",
                    "properties": {
                        "company_name": {
                            "type": "string",
                            "description": "公司名称",
                        }
                    },
                    "required": [],
                },
                handler=get_operation_data,
            ),
            Tool(
                name="get_news",
                description="获取公司相关新闻，包括最新新闻、业务发展方向、投资项目等",
                parameters={
                    "type": "object",
                    "properties": {
                        "company_name": {
                            "type": "string",
                            "description": "公司名称",
                        },
                        "limit": {
                            "type": "integer",
                            "description": "返回新闻数量限制，默认为3",
                        }
                    },
                    "required": [],
                },
                handler=get_news,
            ),
            Tool(
                name="get_announcements",
                description="获取公司公告信息，包括重要公告、债券发行信息、重大事件等",
                parameters={
                    "type": "object",
                    "properties": {
                        "company_name": {
                            "type": "string",
                            "description": "公司名称",
                        }
                    },
                    "required": [],
                },
                handler=get_announcements,
            ),
            Tool(
                name="get_research_reports",
                description="获取公司研究报告，包括信用评级、行业分析、投资价值分析等",
                parameters={
                    "type": "object",
                    "properties": {
                        "company_name": {
                            "type": "string",
                            "description": "公司名称",
                        }
                    },
                    "required": [],
                },
                handler=get_research_reports,
            ),
            Tool(
                name="generate_report",
                description="根据收集的数据生成完整的尽职调查报告",
                parameters={
                    "type": "object",
                    "properties": {
                        "collected_data": {
                            "type": "object",
                            "description": "包含各模块收集数据的字典",
                        }
                    },
                    "required": ["collected_data"],
                },
                handler=generate_report,
            ),
        ]

    def get_tool_definitions(self) -> List[Dict[str, Any]]:
        """获取 OpenAI API 格式的工具定义"""
        return [
            {
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description,
                    "parameters": tool.parameters,
                }
            }
            for tool in self.tools
        ]

    def execute_tool(self, tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """执行工具调用"""
        tool = next((t for t in self.tools if t.name == tool_name), None)
        if not tool:
            return {"error": f"Unknown tool: {tool_name}"}

        try:
            print(f"  [tool] 调用 {tool_name}...")
            result = tool.handler(**arguments)
            return {"success": True, "data": result}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def run_full_due_diligence(self, company_name: str = "苏州国际发展集团有限公司") -> Dict[str, Any]:
        """执行完整的尽职调查流程（模拟 Agent 自动规划）"""
        print("=" * 60)
        print("OpenAI 风格企业尽职调查 Agent")
        print("=" * 60 + "\n")

        start_time = time.time()
        self.collected_data = {}

        # 模拟 Agent 的思考和规划过程
        print("[agent] 我需要对苏州国发集团进行尽职调查。")
        print("[agent] 规划执行步骤:")
        print("[agent]   1. 获取公司基本信息")
        print("[agent]   2. 查询财务数据")
        print("[agent]   3. 查询经营数据")
        print("[agent]   4. 收集相关新闻")
        print("[agent]   5. 获取重要公告")
        print("[agent]   6. 查阅研究报告")
        print("[agent]   7. 生成尽调报告\n")

        # 执行工具调用
        tool_calls = [
            ("basic_info", "get_basic_info", {"company_name": company_name}),
            ("financial_data", "get_financial_data", {"company_name": company_name}),
            ("operation_data", "get_operation_data", {"company_name": company_name}),
            ("news", "get_news", {"company_name": company_name}),
            ("announcements", "get_announcements", {"company_name": company_name}),
            ("research_reports", "get_research_reports", {"company_name": company_name}),
        ]

        for key, tool_name, args in tool_calls:
            result = self.execute_tool(tool_name, args)
            if result.get("success"):
                self.collected_data[key] = result["data"]
            else:
                print(f"  [error] {result.get('error')}")

        # 生成报告
        print("\n[agent] 所有数据收集完成，正在生成尽调报告...")
        report_result = self.execute_tool("generate_report", {"collected_data": self.collected_data})

        total_time = time.time() - start_time

        # 输出结果
        print("\n" + "=" * 60)
        print(f"[agent] 任务完成！总耗时: {total_time:.2f}s")
        print("=" * 60)

        report = report_result["data"]
        with open("尽职调查报告.md", "w", encoding="utf-8") as f:
            f.write(report["full_report"])
        print(f"\n报告已保存: 尽职调查报告.md")

        return {
            "report": report,
            "data": self.collected_data,
            "total_time": total_time,
        }


def main():
    agent = OpenAIStyleAgent()

    # 打印工具定义（示例）
    print("可用工具列表:")
    for tool in agent.tools:
        print(f"  - {tool.name}: {tool.description[:50]}...")
    print()

    # 运行完整尽调
    agent.run_full_due_diligence()


if __name__ == "__main__":
    main()
