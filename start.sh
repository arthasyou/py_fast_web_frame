#!/bin/bash

# 项目根路径
ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"

# 设置 PYTHONPATH 指向 src/
export PYTHONPATH="$ROOT_DIR/src"

# 启动 FastAPI 服务器
.venv/bin/uvicorn app.main:app --reload --host 127.0.0.1 --port 8000 --log-level info