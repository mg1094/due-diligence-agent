"""
任务管理器 - 管理尽调任务的状态和数据
"""
import uuid
import threading
from datetime import datetime
from typing import Dict, Any, Optional, List
from dataclasses import dataclass, field
from enum import Enum

from api.schemas import TaskStatus


@dataclass
class Task:
    """任务数据结构"""
    task_id: str
    company_name: str
    status: TaskStatus
    created_at: datetime
    updated_at: datetime
    current_step: Optional[str] = None
    progress: int = 0
    error_message: Optional[str] = None
    result: Optional[Dict[str, Any]] = None
    report: Optional[Dict[str, Any]] = None
    logs: List[str] = field(default_factory=list)


class TaskManager:
    """
    任务管理器（内存存储版本）
    生产环境可替换为数据库存储
    """

    def __init__(self):
        self._tasks: Dict[str, Task] = {}
        self._lock = threading.RLock()

    def create_task(self, company_name: str) -> str:
        """
        创建新任务

        Args:
            company_name: 公司名称

        Returns:
            task_id: 任务ID
        """
        task_id = str(uuid.uuid4())
        now = datetime.utcnow()

        with self._lock:
            self._tasks[task_id] = Task(
                task_id=task_id,
                company_name=company_name,
                status=TaskStatus.PENDING,
                created_at=now,
                updated_at=now,
                logs=[f"任务创建于 {now.isoformat()}"]
            )

        return task_id

    def get_task(self, task_id: str) -> Optional[Task]:
        """
        获取任务

        Args:
            task_id: 任务ID

        Returns:
            Task 对象或 None
        """
        with self._lock:
            return self._tasks.get(task_id)

    def update_status(self, task_id: str, status: TaskStatus) -> bool:
        """
        更新任务状态

        Args:
            task_id: 任务ID
            status: 新状态

        Returns:
            是否成功
        """
        with self._lock:
            task = self._tasks.get(task_id)
            if not task:
                return False
            task.status = status
            task.updated_at = datetime.utcnow()
            task.logs.append(f"状态更新为: {status}")
            return True

    def update_progress(self, task_id: str, progress: int, step: Optional[str] = None) -> bool:
        """
        更新任务进度

        Args:
            task_id: 任务ID
            progress: 进度 0-100
            step: 当前步骤描述

        Returns:
            是否成功
        """
        with self._lock:
            task = self._tasks.get(task_id)
            if not task:
                return False
            task.progress = max(0, min(100, progress))
            if step:
                task.current_step = step
            task.updated_at = datetime.utcnow()
            if step:
                task.logs.append(f"进度: {task.progress}% - {step}")
            return True

    def set_error(self, task_id: str, error_message: str) -> bool:
        """
        设置任务错误

        Args:
            task_id: 任务ID
            error_message: 错误信息

        Returns:
            是否成功
        """
        with self._lock:
            task = self._tasks.get(task_id)
            if not task:
                return False
            task.status = TaskStatus.FAILED
            task.error_message = error_message
            task.updated_at = datetime.utcnow()
            task.logs.append(f"错误: {error_message}")
            return True

    def set_result(self, task_id: str, result: Dict[str, Any]) -> bool:
        """
        设置任务结果

        Args:
            task_id: 任务ID
            result: 结果数据

        Returns:
            是否成功
        """
        with self._lock:
            task = self._tasks.get(task_id)
            if not task:
                return False
            task.result = result
            task.updated_at = datetime.utcnow()
            return True

    def set_report(self, task_id: str, report: Dict[str, Any]) -> bool:
        """
        设置报告

        Args:
            task_id: 任务ID
            report: 报告数据

        Returns:
            是否成功
        """
        with self._lock:
            task = self._tasks.get(task_id)
            if not task:
                return False
            task.report = report
            task.updated_at = datetime.utcnow()
            task.logs.append("报告已生成")
            return True

    def add_log(self, task_id: str, message: str) -> bool:
        """
        添加日志

        Args:
            task_id: 任务ID
            message: 日志消息

        Returns:
            是否成功
        """
        with self._lock:
            task = self._tasks.get(task_id)
            if not task:
                return False
            task.logs.append(f"[{datetime.utcnow().isoformat()}] {message}")
            return True

    def get_all_tasks(self) -> List[Task]:
        """
        获取所有任务

        Returns:
            任务列表
        """
        with self._lock:
            return list(self._tasks.values())

    def delete_task(self, task_id: str) -> bool:
        """
        删除任务

        Args:
            task_id: 任务ID

        Returns:
            是否成功
        """
        with self._lock:
            if task_id in self._tasks:
                del self._tasks[task_id]
                return True
            return False


# 全局任务管理器实例
_task_manager: Optional[TaskManager] = None


def get_task_manager() -> TaskManager:
    """
    获取全局任务管理器实例

    Returns:
        TaskManager 实例
    """
    global _task_manager
    if _task_manager is None:
        _task_manager = TaskManager()
    return _task_manager
