"""
企业尽职调查 API 服务
使用 FastAPI + SSE 流式输出
"""
import os
import json
from typing import Optional
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from api.schemas import (
    StartDueDiligenceRequest,
    ChatRequest,
    TaskResponse,
    TaskStatusResponse,
    ReportResponse,
    ChatResponse,
    TaskStatus,
)
from api.task_manager import get_task_manager, Task
from api.agent_service import get_agent_service


# 加载环境变量
load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    # 启动时初始化
    print("=" * 60)
    print("企业尽职调查 API 服务启动中...")
    print("=" * 60)
    yield
    # 关闭时清理
    print("服务已停止")


app = FastAPI(
    title="企业尽职调查 API",
    description="基于 Agent 架构的企业尽职调查服务，支持流式输出",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============ 根路径 ============

@app.get("/", tags=["根路径"])
async def root():
    """根路径 - 返回服务信息"""
    return {
        "service": "企业尽职调查 API",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs",
    }


@app.get("/health", tags=["健康检查"])
async def health_check():
    """健康检查端点"""
    return {"status": "healthy"}


# ============ 尽调任务 API ============

@app.post("/api/due-diligence/start", tags=["尽调任务"], response_model=TaskResponse)
async def start_due_diligence(
    request: StartDueDiligenceRequest,
    background_tasks: BackgroundTasks
):
    """
    启动新的尽调任务

    - **company_name**: 公司名称（默认为"苏州国际发展集团有限公司"）
    """
    task_manager = get_task_manager()

    # 创建任务
    task_id = task_manager.create_task(request.company_name)

    return TaskResponse(
        task_id=task_id,
        status=TaskStatus.PENDING,
        message=f"尽调任务已创建，公司: {request.company_name}"
    )


@app.get("/api/due-diligence/{task_id}/stream", tags=["尽调任务"])
async def stream_due_diligence(task_id: str):
    """
    流式获取尽调任务执行过程和结果 (SSE)

    事件类型:
    - **log**: 日志消息
    - **step**: 步骤变化
    - **progress**: 进度更新
    - **data**: 工具返回的数据
    - **completed**: 任务完成
    - **error**: 任务错误
    """
    task_manager = get_task_manager()
    agent_service = get_agent_service()

    # 检查任务是否存在
    task = task_manager.get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="任务不存在")

    # 如果任务已完成，直接返回完成事件
    if task.status == TaskStatus.COMPLETED:
        async def completed_generator():
            from datetime import datetime
            data = {
                "task_id": task_id,
                "report": task.report,
                "timestamp": datetime.utcnow().isoformat()
            }
            yield f"event: completed\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"

        return StreamingResponse(
            completed_generator(),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no",
            },
        )

    # 如果任务已失败，返回错误事件
    if task.status == TaskStatus.FAILED:
        async def error_generator():
            from datetime import datetime
            data = {
                "task_id": task_id,
                "error": task.error_message,
                "timestamp": datetime.utcnow().isoformat()
            }
            yield f"event: error\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"

        return StreamingResponse(
            error_generator(),
            media_type="text/event-stream",
        )

    # 否则开始执行任务并流式返回
    async def generate():
        async for event in agent_service.run_due_diligence_stream(task_id, task.company_name):
            yield event

    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )


@app.get("/api/due-diligence/{task_id}", tags=["尽调任务"], response_model=TaskStatusResponse)
async def get_task_status(task_id: str):
    """获取任务状态"""
    task_manager = get_task_manager()
    task = task_manager.get_task(task_id)

    if not task:
        raise HTTPException(status_code=404, detail="任务不存在")

    return TaskStatusResponse(
        task_id=task.task_id,
        status=task.status,
        company_name=task.company_name,
        created_at=task.created_at,
        updated_at=task.updated_at,
        current_step=task.current_step,
        progress=task.progress,
        error_message=task.error_message,
        result=task.result,
    )


@app.get("/api/due-diligence/{task_id}/report", tags=["尽调任务"], response_model=ReportResponse)
async def get_report(task_id: str):
    """获取生成的尽调报告"""
    task_manager = get_task_manager()
    task = task_manager.get_task(task_id)

    if not task:
        raise HTTPException(status_code=404, detail="任务不存在")

    if task.status != TaskStatus.COMPLETED:
        raise HTTPException(status_code=400, detail="任务尚未完成")

    if not task.report:
        raise HTTPException(status_code=404, detail="报告不存在")

    return ReportResponse(
        task_id=task_id,
        report_title=task.report.get("report_title", ""),
        report_date=task.report.get("report_date", ""),
        full_report=task.report.get("full_report", ""),
    )


@app.get("/api/due-diligence/{task_id}/logs", tags=["尽调任务"])
async def get_task_logs(task_id: str):
    """获取任务日志"""
    task_manager = get_task_manager()
    task = task_manager.get_task(task_id)

    if not task:
        raise HTTPException(status_code=404, detail="任务不存在")

    return {
        "task_id": task_id,
        "logs": task.logs,
    }


@app.delete("/api/due-diligence/{task_id}", tags=["尽调任务"])
async def delete_task(task_id: str):
    """删除任务"""
    task_manager = get_task_manager()
    success = task_manager.delete_task(task_id)

    if not success:
        raise HTTPException(status_code=404, detail="任务不存在")

    return {"message": "任务已删除", "task_id": task_id}


@app.get("/api/tasks", tags=["尽调任务"])
async def list_tasks():
    """列出所有任务"""
    task_manager = get_task_manager()
    tasks = task_manager.get_all_tasks()

    return {
        "total": len(tasks),
        "tasks": [
            {
                "task_id": t.task_id,
                "company_name": t.company_name,
                "status": t.status,
                "created_at": t.created_at.isoformat(),
                "updated_at": t.updated_at.isoformat(),
                "progress": t.progress,
            }
            for t in tasks
        ],
    }


# ============ 对话 API ============

@app.post("/api/chat", tags=["对话"], response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    简单对话接口

    支持的查询:
    - "查询基本信息"
    - "查询财务数据"
    - "查询经营数据"
    - "查询新闻"
    - "查询公告"
    - "查询研究报告"
    """
    agent_service = get_agent_service()
    result = agent_service.chat(request.message, request.task_id)

    return ChatResponse(
        response=result["response"],
        tool_calls=result.get("tool_calls"),
    )


if __name__ == "__main__":
    import uvicorn

    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "8000"))

    print(f"启动 API 服务: http://{host}:{port}")
    print(f"API 文档: http://{host}:{port}/docs")

    uvicorn.run(
        "main_api:app",
        host=host,
        port=port,
        reload=True,
    )
