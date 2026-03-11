#!/bin/bash
# 启动企业尽职调查 API 服务

echo "=========================================="
echo "企业尽职调查 API 服务"
echo "=========================================="

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
echo "激活虚拟环境..."
source venv/bin/activate

# 安装依赖
echo "安装依赖..."
pip install -q -r requirements.txt

# 检查 .env 文件
if [ ! -f ".env" ]; then
    echo "创建 .env 文件..."
    cp .env.example .env
    echo "请编辑 .env 文件配置环境变量"
fi

# 启动服务
echo ""
echo "启动 API 服务..."
echo "API 文档地址: http://localhost:8000/docs"
echo "按 Ctrl+C 停止服务"
echo ""

python3 main_api.py
