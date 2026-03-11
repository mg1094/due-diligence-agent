# 企业尽职调查 Agent 系统

基于 OpenAI Agents 风格的企业尽职调查系统，使用工具调用（Tool Calling）架构。

## 架构概览

```
due-diligence-agent/
├── agent.py              # 基础 Agent 实现
├── agent_openai.py       # OpenAI Agents 风格实现
├── requirements.txt      # 依赖包
├── .env.example         # 环境变量示例
├── tools/               # 工具模块
│   ├── __init__.py
│   ├── basic_info_tool.py
│   ├── financial_data_tool.py
│   ├── operation_data_tool.py
│   ├── news_tool.py
│   ├── announcements_tool.py
│   ├── research_reports_tool.py
│   └── report_generator_tool.py
└── modules/             # 旧版模块（保留参考）
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

```bash
cp .env.example .env
# 编辑 .env 文件，填入你的 OpenAI API Key
```

### 3. 运行 Agent

#### 方式一：自动执行完整尽调

```bash
python agent.py
```

#### 方式二：对话模式

```bash
python agent.py chat
```

对话模式下可以使用的指令：
- "查询基本信息"
- "查询财务数据"
- "查询经营数据"
- "查询新闻"
- "查询公告"
- "查询研究报告"
- "执行完整尽调"

#### 方式三：OpenAI Agents 风格

```bash
python agent_openai.py
```

## Tools（工具）

系统包含以下工具，每个工具都是一个独立的函数，可以被 Agent 调用：

| 工具名称 | 功能描述 |
|---------|---------|
| `get_basic_info` | 获取公司基本信息 |
| `get_financial_data` | 获取财务数据（资产负债表、利润表、现金流量表） |
| `get_operation_data` | 获取经营数据（营收、利润、ROE等） |
| `get_news` | 获取相关新闻 |
| `get_announcements` | 获取重要公告 |
| `get_research_reports` | 获取研究报告和评级 |
| `generate_report` | 生成尽调报告 |

## OpenAI Agents 风格集成

### 工具定义格式

每个工具按照 OpenAI function calling 格式定义：

```python
{
    "type": "function",
    "function": {
        "name": "get_basic_info",
        "description": "获取公司基本信息...",
        "parameters": {
            "type": "object",
            "properties": {
                "company_name": {"type": "string"}
            },
            "required": []
        }
    }
}
```

### 与 OpenAI API 集成示例

```python
from openai import OpenAI
from agent_openai import OpenAIStyleAgent

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
agent = OpenAIStyleAgent()

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "帮我做一份苏州国发集团的尽调报告"}],
    tools=agent.get_tool_definitions(),
)

# 处理工具调用...
```

## 迁移说明

从旧版架构迁移到 Agent 架构：

1. **旧模块** (`modules/`) → 保留作为参考
2. **新工具** (`tools/`) → 纯函数实现，无状态
3. **Agent 协调** → `agent.py` 或 `agent_openai.py` 负责流程编排

## 扩展开发

### 添加新工具

1. 在 `tools/` 目录下创建新文件，例如 `new_tool.py`
2. 实现工具函数，添加文档字符串
3. 在 `tools/__init__.py` 中导出
4. 在 Agent 中注册新工具

### 自定义 Agent

继承或修改 `DueDiligenceAgent` 类，自定义：
- 工具注册逻辑
- 执行流程规划
- 错误处理策略
- 结果汇总方式
