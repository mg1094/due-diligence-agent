"""
Agent 服务层 - 封装 Agent 执行业务逻辑
支持异步执行和流式事件推送
"""
import asyncio
import json
import time
from typing import AsyncGenerator, Dict, Any, Optional, Callable
from datetime import datetime

from api.schemas import TaskStatus
from api.task_manager import TaskManager, get_task_manager


# 事件类型
EVENT_TYPE_PROGRESS = "progress"
EVENT_TYPE_STEP = "step"
EVENT_TYPE_LOG = "log"
EVENT_TYPE_COMPLETED = "completed"
EVENT_TYPE_ERROR = "error"
EVENT_TYPE_DATA = "data"


class AgentService:
    """
    Agent 服务类
    封装尽调任务的执行逻辑
    """

    def __init__(self, task_manager: Optional[TaskManager] = None):
        self.task_manager = task_manager or get_task_manager()

    async def run_due_diligence_stream(
        self,
        task_id: str,
        company_name: str
    ) -> AsyncGenerator[str, None]:
        """
        执行尽调任务并生成 SSE 流式输出

        Args:
            task_id: 任务ID
            company_name: 公司名称

        Yields:
            SSE 格式的字符串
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

        # 更新任务状态为运行中
        self.task_manager.update_status(task_id, TaskStatus.RUNNING)

        yield self._format_sse(EVENT_TYPE_LOG, {
            "message": f"开始对 {company_name} 进行尽职调查",
            "task_id": task_id
        })

        collected_data = {}
        total_steps = 7
        current_step = 0

        # 定义执行步骤
        steps = [
            ("basic_info", "获取公司基本信息", get_basic_info, 15),
            ("financial_data", "查询财务数据", get_financial_data, 28),
            ("operation_data", "查询经营数据", get_operation_data, 43),
            ("news", "收集相关新闻", get_news, 57),
            ("announcements", "获取重要公告", get_announcements, 71),
            ("research_reports", "查阅研究报告", get_research_reports, 85),
        ]

        try:
            # 执行各个步骤
            for key, step_name, tool_func, progress in steps:
                current_step += 1

                # 发送步骤开始事件
                yield self._format_sse(EVENT_TYPE_STEP, {
                    "step": step_name,
                    "step_number": current_step,
                    "total_steps": total_steps,
                    "task_id": task_id
                })

                self.task_manager.update_progress(task_id, progress, step_name)

                # 执行工具（模拟异步）
                yield self._format_sse(EVENT_TYPE_LOG, {
                    "message": f"正在{step_name}...",
                    "task_id": task_id
                })

                # 在线程池中执行同步函数
                result = await asyncio.to_thread(tool_func, company_name=company_name)
                collected_data[key] = result

                # 发送数据事件
                yield self._format_sse(EVENT_TYPE_DATA, {
                    "type": key,
                    "data": result,
                    "task_id": task_id
                })

                yield self._format_sse(EVENT_TYPE_LOG, {
                    "message": f"{step_name}完成",
                    "task_id": task_id
                })

            # 生成报告
            current_step += 1
            yield self._format_sse(EVENT_TYPE_STEP, {
                "step": "生成尽调报告",
                "step_number": current_step,
                "total_steps": total_steps,
                "task_id": task_id
            })

            self.task_manager.update_progress(task_id, 95, "生成尽调报告")

            yield self._format_sse(EVENT_TYPE_LOG, {
                "message": "正在生成尽调报告...",
                "task_id": task_id
            })

            report = await asyncio.to_thread(generate_report, collected_data=collected_data)

            # 保存结果
            self.task_manager.set_result(task_id, collected_data)
            self.task_manager.set_report(task_id, report)
            self.task_manager.update_progress(task_id, 100, "完成")
            self.task_manager.update_status(task_id, TaskStatus.COMPLETED)

            # 发送完成事件
            yield self._format_sse(EVENT_TYPE_PROGRESS, {
                "progress": 100,
                "step": "完成",
                "task_id": task_id
            })

            yield self._format_sse(EVENT_TYPE_LOG, {
                "message": "尽职调查完成！",
                "task_id": task_id
            })

            yield self._format_sse(EVENT_TYPE_COMPLETED, {
                "task_id": task_id,
                "report": report
            })

        except Exception as e:
            error_msg = str(e)
            self.task_manager.set_error(task_id, error_msg)

            yield self._format_sse(EVENT_TYPE_ERROR, {
                "error": error_msg,
                "task_id": task_id
            })

    def chat(
        self,
        message: str,
        task_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        简单对话接口

        Args:
            message: 用户消息
            task_id: 关联的任务ID（可选）

        Returns:
            对话响应
        """
        from tools import (
            get_basic_info,
            get_financial_data,
            get_operation_data,
            get_news,
            get_announcements,
            get_research_reports,
        )

        user_input_lower = message.lower()
        tool_calls = []
        response = ""

        if "基本信息" in message or "basic info" in user_input_lower:
            response = "好的，我来查询公司基本信息..."
            result = get_basic_info()
            tool_calls.append({"tool": "get_basic_info", "result": result})
            response += f"\n\n查询结果:\n{json.dumps(result, ensure_ascii=False, indent=2)}"

        elif "财务" in message or "financial" in user_input_lower:
            response = "好的，我来查询财务数据..."
            result = get_financial_data()
            tool_calls.append({"tool": "get_financial_data", "result": result})
            response += f"\n\n查询结果:\n{json.dumps(result, ensure_ascii=False, indent=2)}"

        elif "经营" in message or "operation" in user_input_lower:
            response = "好的，我来查询经营数据..."
            result = get_operation_data()
            tool_calls.append({"tool": "get_operation_data", "result": result})
            response += f"\n\n查询结果:\n{json.dumps(result, ensure_ascii=False, indent=2)}"

        elif "新闻" in message or "news" in user_input_lower:
            response = "好的，我来查询相关新闻..."
            result = get_news()
            tool_calls.append({"tool": "get_news", "result": result})
            response += f"\n\n查询结果:\n{json.dumps(result, ensure_ascii=False, indent=2)}"

        elif "公告" in message or "announcement" in user_input_lower:
            response = "好的，我来查询公告信息..."
            result = get_announcements()
            tool_calls.append({"tool": "get_announcements", "result": result})
            response += f"\n\n查询结果:\n{json.dumps(result, ensure_ascii=False, indent=2)}"

        elif "研究报告" in message or "research" in user_input_lower:
            response = "好的，我来查询研究报告..."
            result = get_research_reports()
            tool_calls.append({"tool": "get_research_reports", "result": result})
            response += f"\n\n查询结果:\n{json.dumps(result, ensure_ascii=False, indent=2)}"

        else:
            response = """我可以帮你进行企业尽职调查！你可以问我：

- "查询基本信息" - 获取公司基本情况
- "查询财务数据" - 获取财务报表
- "查询经营数据" - 获取经营指标
- "查询新闻" - 获取相关新闻
- "查询公告" - 获取重要公告
- "查询研究报告" - 获取研究分析

或者使用 /api/due-diligence/start 启动完整的尽调任务！
"""

        return {
            "response": response,
            "tool_calls": tool_calls if tool_calls else None
        }

    def _format_sse(self, event_type: str, data: Dict[str, Any]) -> str:
        """
        格式化 SSE 事件

        Args:
            event_type: 事件类型
            data: 事件数据

        Returns:
            SSE 格式字符串
        """
        data["timestamp"] = datetime.utcnow().isoformat()
        json_data = json.dumps(data, ensure_ascii=False)
        return f"event: {event_type}\ndata: {json_data}\n\n"


# 全局 Agent 服务实例
_agent_service: Optional[AgentService] = None


def get_agent_service() -> AgentService:
    """
    获取全局 Agent 服务实例

    Returns:
        AgentService 实例
    """
    global _agent_service
    if _agent_service is None:
        _agent_service = AgentService()
    return _agent_service
