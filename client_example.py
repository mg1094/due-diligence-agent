"""
API 客户端示例
演示如何调用尽调 API 并处理流式输出
"""
import requests
import json
import sys
import time

BASE_URL = "http://localhost:8000"


def print_separator(title=""):
    """打印分隔线"""
    print("\n" + "=" * 60)
    if title:
        print(f"  {title}")
        print("=" * 60)


def example_1_start_and_stream():
    """示例 1: 启动任务并流式获取结果"""
    print_separator("示例 1: 启动尽调任务并流式获取结果")

    # 1. 启动任务
    print("\n[1] 启动尽调任务...")
    response = requests.post(
        f"{BASE_URL}/api/due-diligence/start",
        json={"company_name": "苏州国际发展集团有限公司"}
    )
    result = response.json()
    task_id = result["task_id"]
    print(f"    任务ID: {task_id}")
    print(f"    状态: {result['status']}")

    # 2. 连接 SSE 流
    print("\n[2] 连接流式输出...")
    print("-" * 60)

    response = requests.get(
        f"{BASE_URL}/api/due-diligence/{task_id}/stream",
        stream=True
    )

    # 处理 SSE 流
    buffer = ""
    for line in response.iter_lines(decode_unicode=True):
        if line:
            buffer += line + "\n"
        else:
            if buffer.strip():
                parse_sse_event(buffer)
            buffer = ""

    if buffer.strip():
        parse_sse_event(buffer)


def parse_sse_event(buffer):
    """解析 SSE 事件"""
    event_type = None
    data = None

    lines = buffer.strip().split("\n")
    for line in lines:
        if line.startswith("event:"):
            event_type = line[len("event:"):].strip()
        elif line.startswith("data:"):
            data_str = line[len("data:"):].strip()
            try:
                data = json.loads(data_str)
            except:
                data = data_str

    if event_type and data:
        print_event(event_type, data)


def print_event(event_type, data):
    """打印事件"""
    if event_type == "log":
        print(f"[LOG] {data.get('message', '')}")
    elif event_type == "step":
        print(f"[STEP] {data.get('step', '')} ({data.get('step_number', 0)}/{data.get('total_steps', 0)})")
    elif event_type == "progress":
        print(f"[PROGRESS] {data.get('progress', 0)}% - {data.get('step', '')}")
    elif event_type == "data":
        print(f"[DATA] 收到 {data.get('type', 'data')} 数据")
    elif event_type == "completed":
        print("\n" + "=" * 60)
        print("[COMPLETED] 任务完成！")
        report = data.get("report", {})
        print(f"报告标题: {report.get('report_title', '')}")
        print(f"报告日期: {report.get('report_date', '')}")
        print("=" * 60)
    elif event_type == "error":
        print(f"[ERROR] {data.get('error', '')}")


def example_2_get_task_status():
    """示例 2: 查询任务状态"""
    print_separator("示例 2: 查询任务状态")

    # 先启动一个任务
    response = requests.post(
        f"{BASE_URL}/api/due-diligence/start",
        json={"company_name": "苏州国际发展集团有限公司"}
    )
    task_id = response.json()["task_id"]

    # 查询任务状态
    print(f"\n查询任务 {task_id} 的状态...")
    response = requests.get(f"{BASE_URL}/api/due-diligence/{task_id}")
    status = response.json()
    print(f"状态: {status['status']}")
    print(f"公司: {status['company_name']}")
    print(f"进度: {status['progress']}%")


def example_3_chat():
    """示例 3: 对话接口"""
    print_separator("示例 3: 对话接口")

    queries = [
        "查询基本信息",
        "查询财务数据",
        "查询新闻",
    ]

    for query in queries:
        print(f"\n用户: {query}")
        response = requests.post(
            f"{BASE_URL}/api/chat",
            json={"message": query}
        )
        result = response.json()
        print(f"Agent: {result['response'][:200]}...")


def example_4_list_tasks():
    """示例 4: 列出所有任务"""
    print_separator("示例 4: 列出所有任务")

    response = requests.get(f"{BASE_URL}/api/tasks")
    result = response.json()
    print(f"\n总任务数: {result['total']}")
    for task in result['tasks']:
        print(f"  - {task['task_id']}: {task['company_name']} ({task['status']})")


def main():
    """主函数"""
    print("企业尽职调查 API 客户端示例")
    print(f"服务地址: {BASE_URL}")

    # 检查服务是否运行
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code != 200:
            print("服务未正常响应")
            return
    except:
        print("无法连接到服务，请先运行:")
        print("  python main_api.py")
        print("或:")
        print("  ./start.sh")
        return

    # 运行示例
    examples = [
        ("启动并流式获取结果", example_1_start_and_stream),
        ("查询任务状态", example_2_get_task_status),
        ("对话接口", example_3_chat),
        ("列出所有任务", example_4_list_tasks),
    ]

    print("\n可用示例:")
    for i, (name, _) in enumerate(examples, 1):
        print(f"  {i}. {name}")
    print("  0. 运行所有示例")

    choice = input("\n请选择 (0-{}): ".format(len(examples))).strip()

    if choice == "0":
        for name, func in examples:
            try:
                func()
                time.sleep(1)
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"示例执行失败: {e}")
    elif choice.isdigit() and 1 <= int(choice) <= len(examples):
        _, func = examples[int(choice) - 1]
        func()


if __name__ == "__main__":
    main()
