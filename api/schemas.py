"""
API 数据模型定义
"""
from enum import Enum
from typing import Dict, Any, Optional, List
from datetime import datetime
from pydantic import BaseModel, Field


# ============ 任务状态枚举 ============

class TaskStatus(str, Enum):
    """任务状态枚举"""
    PENDING = "pending"
    RUNNING = "running"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


# ============ 请求模型 ============

class StartDueDiligenceRequest(BaseModel):
    """启动尽调任务请求"""
    company_name: str = Field(
        default="苏州国际发展集团有限公司",
        description="公司名称",
        examples=["苏州国际发展集团有限公司"]
    )


class ChatRequest(BaseModel):
    """对话请求"""
    message: str = Field(
        ...,
        description="用户消息",
        examples=["查询公司基本信息"]
    )
    task_id: Optional[str] = Field(
        default=None,
        description="关联的任务ID（可选）"
    )


# ============ 响应模型 ============

class TaskResponse(BaseModel):
    """任务创建响应"""
    task_id: str = Field(..., description="任务ID")
    status: TaskStatus = Field(..., description="任务状态")
    message: str = Field(..., description="消息")


class TaskStatusResponse(BaseModel):
    """任务状态响应"""
    task_id: str = Field(..., description="任务ID")
    status: TaskStatus = Field(..., description="任务状态")
    company_name: Optional[str] = Field(None, description="公司名称")
    created_at: datetime = Field(..., description="创建时间")
    updated_at: datetime = Field(..., description="更新时间")
    current_step: Optional[str] = Field(None, description="当前步骤")
    progress: Optional[int] = Field(None, description="进度 0-100")
    error_message: Optional[str] = Field(None, description="错误信息")
    result: Optional[Dict[str, Any]] = Field(None, description="结果数据")


class ReportResponse(BaseModel):
    """报告响应"""
    task_id: str = Field(..., description="任务ID")
    report_title: str = Field(..., description="报告标题")
    report_date: str = Field(..., description="报告日期")
    full_report: str = Field(..., description="完整报告内容（Markdown）")


class ChatResponse(BaseModel):
    """对话响应"""
    response: str = Field(..., description="Agent 回复")
    tool_calls: Optional[List[Dict[str, Any]]] = Field(None, description="工具调用记录")


# ============ SSE 事件模型 ============

class SSEEvent(BaseModel):
    """SSE 事件基类"""
    event: str = Field(..., description="事件类型")
    data: Dict[str, Any] = Field(..., description="事件数据")
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class TaskProgressEvent(SSEEvent):
    """任务进度事件"""
    event: str = "progress"


class TaskStepEvent(SSEEvent):
    """任务步骤事件"""
    event: str = "step"


class TaskCompletedEvent(SSEEvent):
    """任务完成事件"""
    event: str = "completed"


class TaskErrorEvent(SSEEvent):
    """任务错误事件"""
    event: str = "error"


class LogEvent(SSEEvent):
    """日志事件"""
    event: str = "log"
