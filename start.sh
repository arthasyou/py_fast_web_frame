#!/bin/bash

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 项目根路径
ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"

# 设置 PYTHONPATH 指向 src/
export PYTHONPATH="$ROOT_DIR/src"

# 加载环境变量
if [ -f "$ROOT_DIR/.env" ]; then
    # 读取 .env 文件中的 PORT 和 HOST 配置
    export $(grep -E '^(PORT|HOST)=' "$ROOT_DIR/.env" | xargs)
else
    echo -e "${YELLOW}警告: 未找到 .env 文件，使用默认配置${NC}"
fi

# 使用环境变量或默认值
HOST="${HOST:-127.0.0.1}"
PORT="${PORT:-8080}"

echo -e "${BLUE}服务配置: HOST=$HOST, PORT=$PORT${NC}"

# 日志文件路径
LOG_DIR="$ROOT_DIR/logs"
LOG_FILE="$LOG_DIR/uvicorn.log"
PID_FILE="$LOG_DIR/uvicorn.pid"

# 确保日志目录存在
mkdir -p "$LOG_DIR"

# 检查是否已有服务在运行
if [ -f "$PID_FILE" ]; then
    OLD_PID=$(cat "$PID_FILE")
    if kill -0 "$OLD_PID" 2>/dev/null; then
        echo -e "${YELLOW}⚠️  服务已在运行中 (PID: $OLD_PID)${NC}"
        echo -e "${YELLOW}如需重启，请先运行 ./stop.sh${NC}"
        exit 1
    else
        # PID 文件存在但进程已死，清理 PID 文件
        rm -f "$PID_FILE"
    fi
fi

# 检查端口是否被占用
if lsof -Pi :$PORT -sTCP:LISTEN -t >/dev/null ; then
    echo -e "${RED}✗ 端口 $PORT 已被占用${NC}"
    echo -e "${YELLOW}请先停止占用该端口的服务或修改 .env 文件中的 PORT 配置${NC}"
    exit 1
fi

# 解析命令行参数
DAEMON_MODE=false
VERBOSE=false

while [[ $# -gt 0 ]]; do
    case $1 in
        -d|--daemon)
            DAEMON_MODE=true
            shift
            ;;
        -v|--verbose)
            VERBOSE=true
            shift
            ;;
        -h|--help)
            echo "使用方法: $0 [选项]"
            echo ""
            echo "选项:"
            echo "  -d, --daemon    在后台守护进程模式运行"
            echo "  -v, --verbose   显示详细输出"
            echo "  -h, --help      显示此帮助信息"
            echo ""
            echo "配置:"
            echo "  端口和主机配置请在 .env 文件中设置"
            echo "  PORT=$PORT (当前值)"
            echo "  HOST=$HOST (当前值)"
            echo ""
            echo "示例:"
            echo "  $0              # 前台运行（开发模式）"
            echo "  $0 -d           # 后台守护进程运行"
            echo "  $0 -d -v        # 后台运行并显示详细信息"
            exit 0
            ;;
        *)
            echo -e "${RED}未知选项: $1${NC}"
            echo "使用 $0 --help 查看帮助"
            exit 1
            ;;
    esac
done

if [ "$DAEMON_MODE" = true ]; then
    # 后台守护进程模式
    echo -e "${YELLOW}正在以守护进程模式启动服务...${NC}"
    
    # 使用 nohup 在后台运行，并将输出重定向到日志文件
    nohup .venv/bin/uvicorn app.main:app \
        --host "$HOST" \
        --port "$PORT" \
        --log-level info \
        --workers 1 \
        >> "$LOG_FILE" 2>&1 &
    
    # 获取进程 PID
    PID=$!
    
    # 保存 PID 到文件
    echo $PID > "$PID_FILE"
    
    # 等待服务启动
    echo -e "${YELLOW}等待服务启动...${NC}"
    sleep 2
    
    # 检查服务是否成功启动
    if kill -0 $PID 2>/dev/null; then
        echo -e "${GREEN}✓ 服务已成功启动${NC}"
        echo -e "${BLUE}  PID: $PID${NC}"
        echo -e "${BLUE}  日志: $LOG_FILE${NC}"
        echo -e "${BLUE}  URL: http://$HOST:$PORT${NC}"
        
        if [ "$VERBOSE" = true ]; then
            echo -e "${YELLOW}显示最近的日志:${NC}"
            tail -n 10 "$LOG_FILE"
        fi
        
        echo ""
        echo -e "${GREEN}提示:${NC}"
        echo -e "  查看日志: tail -f $LOG_FILE"
        echo -e "  停止服务: ./stop.sh"
        echo -e "  重启服务: ./restart.sh"
    else
        echo -e "${RED}✗ 服务启动失败${NC}"
        echo -e "${YELLOW}请查看日志文件: $LOG_FILE${NC}"
        tail -n 20 "$LOG_FILE"
        rm -f "$PID_FILE"
        exit 1
    fi
else
    # 前台开发模式（带自动重载）
    echo -e "${YELLOW}正在以开发模式启动服务（自动重载）...${NC}"
    echo -e "${BLUE}按 Ctrl+C 停止服务${NC}"
    echo ""
    
    # 前台运行，带自动重载
    .venv/bin/uvicorn app.main:app \
        --reload \
        --host "$HOST" \
        --port "$PORT" \
        --log-level info
fi