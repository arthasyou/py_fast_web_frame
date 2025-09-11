#!/bin/bash

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 项目根路径
ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"
PID_FILE="$ROOT_DIR/logs/uvicorn.pid"

# 加载环境变量以获取端口配置
if [ -f "$ROOT_DIR/.env" ]; then
    # 读取 .env 文件中的 PORT 配置
    export $(grep -E '^PORT=' "$ROOT_DIR/.env" | xargs)
fi

# 使用环境变量或默认值
PORT="${PORT:-8080}"

echo -e "${BLUE}停止端口 $PORT 上的服务${NC}"

# 首先检查 PID 文件
if [ -f "$PID_FILE" ]; then
    PID=$(cat "$PID_FILE")
    echo -e "${YELLOW}从 PID 文件找到进程: $PID${NC}"
    
    if kill -0 "$PID" 2>/dev/null; then
        echo -e "${YELLOW}正在停止进程 $PID...${NC}"
        kill -TERM "$PID"
        
        # 等待进程结束（最多等待5秒）
        COUNTER=0
        while kill -0 "$PID" 2>/dev/null; do
            if [ $COUNTER -ge 5 ]; then
                echo -e "${YELLOW}进程 $PID 未响应 TERM 信号，发送 KILL 信号...${NC}"
                kill -KILL "$PID"
                break
            fi
            sleep 1
            COUNTER=$((COUNTER + 1))
        done
        
        if ! kill -0 "$PID" 2>/dev/null; then
            echo -e "${GREEN}✓ 进程 $PID 已停止${NC}"
            rm -f "$PID_FILE"
        else
            echo -e "${RED}✗ 无法停止进程 $PID${NC}"
            exit 1
        fi
    else
        echo -e "${YELLOW}PID 文件中的进程已不存在，清理 PID 文件${NC}"
        rm -f "$PID_FILE"
    fi
fi

# 查找运行中的 uvicorn 进程
echo -e "${YELLOW}正在查找其他 uvicorn 进程...${NC}"

# 查找包含 "app.main:app" 的 uvicorn 进程
PIDS=$(ps aux | grep -E "uvicorn.*app.main:app" | grep -v grep | awk '{print $2}')

if [ -z "$PIDS" ]; then
    echo -e "${YELLOW}没有找到其他运行中的 uvicorn 进程${NC}"
    
    # 额外检查是否有监听指定端口的进程
    PORT_PID=$(lsof -ti:$PORT)
    if [ ! -z "$PORT_PID" ]; then
        echo -e "${YELLOW}发现进程 $PORT_PID 正在监听端口 $PORT${NC}"
        echo -e "${YELLOW}是否要停止这个进程？(y/n)${NC}"
        read -r response
        if [[ "$response" =~ ^[Yy]$ ]]; then
            kill -TERM $PORT_PID
            sleep 1
            # 检查进程是否已停止
            if kill -0 $PORT_PID 2>/dev/null; then
                echo -e "${YELLOW}进程未响应 TERM 信号，发送 KILL 信号...${NC}"
                kill -KILL $PORT_PID
            fi
            echo -e "${GREEN}✓ 已停止端口 $PORT 上的进程${NC}"
        fi
    else
        echo -e "${GREEN}端口 $PORT 上没有运行的服务${NC}"
    fi
else
    # 停止找到的进程
    echo -e "${YELLOW}找到以下 uvicorn 进程: $PIDS${NC}"
    
    for PID in $PIDS; do
        echo -e "${YELLOW}正在停止进程 $PID...${NC}"
        kill -TERM $PID
        
        # 等待进程结束（最多等待5秒）
        COUNTER=0
        while kill -0 $PID 2>/dev/null; do
            if [ $COUNTER -ge 5 ]; then
                echo -e "${YELLOW}进程 $PID 未响应 TERM 信号，发送 KILL 信号...${NC}"
                kill -KILL $PID
                break
            fi
            sleep 1
            COUNTER=$((COUNTER + 1))
        done
        
        if ! kill -0 $PID 2>/dev/null; then
            echo -e "${GREEN}✓ 进程 $PID 已停止${NC}"
        else
            echo -e "${RED}✗ 无法停止进程 $PID${NC}"
        fi
    done
fi

echo -e "${GREEN}✓ 完成${NC}"