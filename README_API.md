# 企业尽职调查 API 服务

基于 **FastAPI + SSE 流式输出** 的企业尽职调查服务，使用 Agent 架构。

## 功能特性

- 🚀 **FastAPI 框架** - 高性能、自动生成 OpenAPI 文档
- 📡 **SSE 流式输出** - 实时推送任务进度和结果
- 🤖 **Agent 架构** - 工具调用模式，易于扩展
- 📋 **任务管理** - 完整的任务生命周期管理
- 💬 **对话接口** - 支持简单的对话式查询

## 快速开始

### 方式一：使用启动脚本

```bash
# 1. 赋予执行权限
chmod +x start.sh

# 2. 启动服务
./start.sh
```

### 方式二：手动启动

```bash
# 1. 创建虚拟环境
python3 -m venv venv
source venv/bin/activate

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置环境变量
cp .env.example .env
# 编辑 .env 文件（可选）

# 4. 启动服务
python main_api.py
```

### 访问服务

启动成功后访问：

- **API 服务**: http://localhost:8000
- **API 文档 (Swagger)**: http://localhost:8000/docs
- **API 文档 (Redoc)**: http://localhost:8000/redoc
- **健康检查**: http://localhost:8000/health

## API 接口

### 1. 启动尽调任务

```http
POST /api/due-diligence/start
Content-Type: application/json

{
  "company_name": "苏州国际发展集团有限公司"
}
```

响应:
```json
{
  "task_id": "uuid-string",
  "status": "pending",
  "message": "尽调任务已创建"
}
```

### 2. 流式获取任务结果 (SSE)

```http
GET /api/due-diligence/{task_id}/stream
Accept: text/event-stream
```

**事件类型**:

| 事件类型 | 说明 |
|---------|------|
| `log` | 日志消息 |
| `step` | 步骤变化 |
| `progress` | 进度更新 (0-100) |
| `data` | 工具返回的数据 |
| `completed` | 任务完成 |
| `error` | 任务错误 |

**SSE 示例**:
```
event: log
data: {"message": "开始对 xxx 进行尽职调查", "timestamp": "..."}

event: step
data: {"step": "获取公司基本信息", "step_number": 1, "total_steps": 7}

event: data
data: {"type": "basic_info", "data": {...}}

event: completed
data: {"report": {...}}
```

### 3. 查询任务状态

```http
GET /api/due-diligence/{task_id}
```

### 4. 获取报告

```http
GET /api/due-diligence/{task_id}/report
```

### 5. 对话接口

```http
POST /api/chat
Content-Type: application/json

{
  "message": "查询基本信息"
}
```

支持的查询:
- "查询基本信息"
- "查询财务数据"
- "查询经营数据"
- "查询新闻"
- "查询公告"
- "查询研究报告"

### 6. 其他接口

```http
# 列出所有任务
GET /api/tasks

# 获取任务日志
GET /api/due-diligence/{task_id}/logs

# 删除任务
DELETE /api/due-diligence/{task_id}
```

## Python 客户端示例

### 使用 requests 库

```python
import requests
import json

BASE_URL = "http://localhost:8000"

# 1. 启动任务
response = requests.post(
    f"{BASE_URL}/api/due-diligence/start",
    json={"company_name": "苏州国际发展集团有限公司"}
)
task_id = response.json()["task_id"]

# 2. 流式获取结果
response = requests.get(
    f"{BASE_URL}/api/due-diligence/{task_id}/stream",
    stream=True
)

for line in response.iter_lines(decode_unicode=True):
    if line.startswith("data:"):
        data = json.loads(line[5:])
        print(data)
```

### 完整示例

运行客户端示例:
```bash
python client_example.py
```

## 项目结构

```
due-diligence-agent/
├── main_api.py              # FastAPI 主入口
├── api/
│   ├── __init__.py
│   ├── schemas.py           # Pydantic 数据模型
│   ├── task_manager.py      # 任务管理器
│   └── agent_service.py     # Agent 服务层
├── tools/                   # 工具函数
│   ├── __init__.py
│   ├── basic_info_tool.py
│   ├── financial_data_tool.py
│   └── ...
├── client_example.py        # 客户端示例
├── start.sh                 # 启动脚本
├── requirements.txt         # 依赖包
├── .env.example            # 环境变量示例
└── README_API.md           # 本文档
```

## 配置说明

编辑 `.env` 文件:

```env
# API 服务配置
HOST=0.0.0.0
PORT=8000

# OpenAI API 配置 (可选，用于未来扩展)
OPENAI_API_KEY=your_api_key_here
```

## 架构说明

### 分层架构

```
┌─────────────────────────────────┐
│   FastAPI 路由层 (main_api.py)  │
├─────────────────────────────────┤
│   Agent 服务层 (agent_service)  │
├─────────────────────────────────┤
│   任务管理层 (task_manager)     │
├─────────────────────────────────┤
│   工具层 (tools/)               │
└─────────────────────────────────┘
```

### 任务状态流转

```
pending → running → processing → completed
               ↓
             failed
```

## 开发说明

### 添加新工具

1. 在 `tools/` 目录创建新的工具函数
2. 在 `tools/__init__.py` 中导出
3. 在 `api/agent_service.py` 中添加调用逻辑

### 扩展 API

1. 在 `api/schemas.py` 添加数据模型
2. 在 `main_api.py` 添加新的路由
3. 在 `api/agent_service.py` 实现业务逻辑

## 生产部署

### 使用 Gunicorn + Uvicorn

```bash
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main_api:app
```

### 使用 Docker

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000
CMD ["uvicorn", "main_api:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 许可证

MIT License
