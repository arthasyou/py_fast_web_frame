#!/bin/bash

# 设置工作目录
cd "$(dirname "$0")"

# 设置PYTHONPATH以便测试可以找到src中的模块
export PYTHONPATH="${PWD}/src:${PYTHONPATH}"

# 运行测试
echo "运行测试..."
uv run pytest tests/ -v "$@"

# 检查退出码
if [ $? -eq 0 ]; then
    echo "✅ 所有测试通过"
else
    echo "❌ 测试失败"
    exit 1
fi