#!/bin/bash

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}重启 FastAPI 服务${NC}"

# 先停止服务
echo -e "${YELLOW}1. 停止当前服务...${NC}"
./stop.sh

# 等待1秒确保进程完全结束
sleep 1

# 启动服务
echo -e "${YELLOW}2. 启动服务...${NC}"
./start.sh "$@"