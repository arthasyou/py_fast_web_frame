# FastAPI 生产级项目模板 🚀

[English](README.md) | 简体中文

一个现代化、功能完备的 FastAPI 项目模板，包含生产环境所需的所有最佳实践和配置。

## ✨ 核心特性

### 🏗️ 架构设计
- **现代化异步框架**: 基于 FastAPI 的高性能异步 Web 框架
- **清晰的项目结构**: 分层架构设计，关注点分离
- **模块化设计**: 易于扩展和维护的代码组织

### 🔒 安全特性
- **JWT 认证**: 内置 JWT token 生成和验证
- **密码加密**: 使用 bcrypt 进行安全的密码哈希
- **CORS 配置**: 灵活的跨域资源共享配置
- **安全中间件**: 请求ID追踪、安全头部配置

### 📊 数据库支持
- **SQLAlchemy ORM**: 强大的对象关系映射
- **Alembic 迁移**: 数据库版本控制和迁移管理
- **多数据库支持**: PostgreSQL（生产）、SQLite（开发）
- **连接池管理**: 优化的数据库连接处理

### 📝 日志和监控
- **结构化日志**: 基于 Loguru 的 JSON 格式日志
- **请求追踪**: 每个请求的唯一 ID 追踪
- **性能监控**: 请求处理时间记录
- **错误追踪**: 统一的异常处理和错误日志

### 🧪 测试和质量
- **测试框架**: pytest + 异步测试支持
- **代码覆盖率**: 内置覆盖率报告
- **代码质量工具**: Black、isort、flake8、mypy
- **Pre-commit hooks**: 自动化代码质量检查

### 🚀 开发体验
- **热重载**: 开发环境自动重载
- **环境管理**: 基于 .env 的配置管理
- **类型安全**: 完整的类型提示和 Pydantic 验证
- **API 文档**: 自动生成的 Swagger/ReDoc 文档

## 🏗️ 项目结构

```
py-fast-web-frame/
├── src/
│   └── app/
│       ├── api/                # API 路由层
│       │   ├── v1/            # API v1 版本
│       │   └── v2/            # API v2 版本（预留）
│       ├── core/              # 核心功能模块
│       │   ├── config.py      # 应用配置
│       │   ├── security.py    # 安全工具
│       │   ├── middleware.py  # 中间件
│       │   ├── logging.py     # 日志配置
│       │   └── exceptions.py  # 异常处理
│       ├── db/                # 数据库相关
│       │   ├── base.py        # 数据库基类
│       │   └── session.py     # 会话管理
│       ├── models/            # 数据模型
│       │   ├── base.py        # 模型基类
│       │   └── user.py        # 用户模型示例
│       ├── services/          # 业务逻辑层
│       ├── deps/              # 依赖注入
│       └── main.py            # 应用入口
├── tests/                     # 测试目录
│   ├── conftest.py           # 测试配置
│   ├── test_health.py        # 健康检查测试
│   └── test_hello.py         # API 测试示例
├── alembic/                   # 数据库迁移
├── .env.example              # 环境变量示例
├── .gitignore                # Git 忽略文件
├── .pre-commit-config.yaml   # Pre-commit 配置
├── pyproject.toml            # 项目配置
├── Dockerfile                # Docker 镜像
├── docker-compose.yml        # Docker Compose 配置
├── init_project.py           # 项目初始化脚本
└── start.sh                  # 启动脚本
```

## 🚀 快速开始

### 前置要求

- Python 3.11+
- [uv](https://github.com/astral-sh/uv) (推荐的 Python 包管理器)

### 方式一：使用项目初始化脚本（推荐）

```bash
# 1. 克隆模板仓库
git clone https://github.com/yourusername/py-fast-web-frame.git
cd py-fast-web-frame

# 2. 使用初始化脚本创建新项目
python init_project.py my-awesome-api

# 3. 进入新项目目录
cd my-awesome-api

# 4. 启动开发服务器
./start.sh
```

初始化脚本会自动：
- ✅ 复制所有模板文件
- ✅ 替换项目名称
- ✅ 创建 .env 文件
- ✅ 生成安全的 SECRET_KEY
- ✅ 初始化 Git 仓库
- ✅ 安装所有依赖（如果安装了 uv）

### 方式二：手动设置

```bash
# 1. 克隆并重命名项目
git clone https://github.com/yourusername/py-fast-web-frame.git my-project
cd my-project

# 2. 安装依赖
uv sync --all-extras

# 3. 设置环境变量
cp .env.example .env
# 编辑 .env 文件，设置必要的配置

# 4. 启动开发服务器
./start.sh
```

## 📦 依赖管理

本项目推荐使用 [uv](https://github.com/astral-sh/uv) 进行依赖管理，它比 pip 更快更可靠。

```bash
# 安装所有依赖（包括开发依赖）
uv sync --all-extras

# 仅安装生产依赖
uv sync

# 添加新依赖
uv add package-name

# 添加开发依赖
uv add --dev package-name
```

## 🔧 配置说明

所有配置通过环境变量管理，支持 `.env` 文件：

```env
# === 应用配置 ===
APP_NAME=我的API服务
APP_VERSION=0.1.0
DEBUG=True                      # 生产环境设为 False
ENVIRONMENT=development         # development/staging/production

# === 服务器配置 ===
HOST=0.0.0.0
PORT=8000
WORKERS=1                       # 生产环境建议设置为 CPU 核心数
RELOAD=True                     # 生产环境设为 False

# === 数据库配置 ===
# SQLite (开发环境)
DATABASE_URL=sqlite:///./app.db

# PostgreSQL (生产环境)
# DATABASE_URL=postgresql://user:password@localhost:5432/dbname

# === 安全配置 ===
SECRET_KEY=your-secret-key-here-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# === CORS 配置 ===
# JSON 数组格式
CORS_ORIGINS=["http://localhost:3000","http://localhost:8080"]
# 或逗号分隔格式
# CORS_ORIGINS=http://localhost:3000,http://localhost:8080

# === 日志配置 ===
LOG_LEVEL=INFO                  # DEBUG/INFO/WARNING/ERROR
LOG_FORMAT=json                 # json/text

# === Redis 配置（可选）===
# REDIS_URL=redis://localhost:6379/0
```

## 🗄️ 数据库操作

### 数据库迁移

```bash
# 创建新的迁移文件
alembic revision --autogenerate -m "添加用户表"

# 执行迁移到最新版本
alembic upgrade head

# 回滚到上一个版本
alembic downgrade -1

# 查看迁移历史
alembic history

# 查看当前版本
alembic current
```

### 数据库模型示例

```python
from sqlalchemy import Column, String, Boolean
from app.models.base import Base

class User(Base):
    """用户模型"""
    email = Column(String, unique=True, index=True, nullable=False)
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
```

## 🧪 测试

### 运行测试

```bash
# 运行所有测试
PYTHONPATH=./src .venv/bin/python -m pytest

# 运行测试并显示覆盖率
PYTHONPATH=./src .venv/bin/python -m pytest --cov=app tests/

# 生成 HTML 覆盖率报告
PYTHONPATH=./src .venv/bin/python -m pytest --cov=app --cov-report=html tests/

# 运行特定测试文件
PYTHONPATH=./src .venv/bin/python -m pytest tests/test_health.py -v
```

### 编写测试

```python
import pytest
from fastapi import status

def test_create_user(client, db_session):
    """测试创建用户"""
    response = client.post(
        "/api/v1/users/",
        json={
            "email": "test@example.com",
            "username": "testuser",
            "password": "strongpassword"
        }
    )
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["email"] == "test@example.com"
    assert "password" not in data
```

## 🛠️ 开发工具

### 代码格式化

```bash
# 使用 Black 格式化代码
black src tests

# 使用 isort 排序导入
isort src tests

# 一次性运行所有格式化
black src tests && isort src tests
```

### 代码检查

```bash
# 类型检查
mypy src

# 代码风格检查
flake8 src tests

# 运行所有检查
flake8 src tests && mypy src
```

### Pre-commit Hooks

```bash
# 安装 pre-commit hooks
pre-commit install

# 手动运行所有 hooks
pre-commit run --all-files

# 更新 hooks 版本
pre-commit autoupdate
```

## 📚 API 文档

启动服务器后，可以访问自动生成的 API 文档：

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI Schema**: http://localhost:8000/openapi.json

### API 端点示例

```bash
# 健康检查
curl http://localhost:8000/health

# Hello World
curl http://localhost:8000/api/v1/hello/hello
```

## 🐳 Docker 部署

### 使用 Docker

```bash
# 构建镜像
docker build -t my-fastapi-app .

# 运行容器
docker run -d \
  --name my-app \
  -p 8000:8000 \
  --env-file .env \
  my-fastapi-app

# 查看日志
docker logs -f my-app
```

### 使用 Docker Compose

```bash
# 启动所有服务（应用 + 数据库）
docker-compose up -d

# 查看服务状态
docker-compose ps

# 查看日志
docker-compose logs -f app

# 停止所有服务
docker-compose down

# 停止并删除数据卷
docker-compose down -v
```

## 🔒 安全最佳实践

1. **环境变量安全**
   - 永远不要提交 `.env` 文件到版本控制
   - 使用强密码和复杂的 SECRET_KEY
   - 为不同环境使用不同的配置

2. **API 安全**
   - 实施适当的认证和授权
   - 配置 CORS 只允许可信域名
   - 使用 HTTPS（通过反向代理）
   - 实施请求速率限制

3. **数据库安全**
   - 使用参数化查询（SQLAlchemy 自动处理）
   - 定期备份数据库
   - 使用强密码和适当的访问控制

4. **依赖安全**
   - 定期更新依赖包
   - 使用 `pip-audit` 检查安全漏洞
   - 在 CI/CD 中集成安全扫描

## 🚀 生产部署建议

### 1. 环境配置
```env
DEBUG=False
ENVIRONMENT=production
RELOAD=False
LOG_FORMAT=json
```

### 2. 使用生产级 ASGI 服务器
```bash
# 使用 Gunicorn + Uvicorn Workers
gunicorn app.main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000
```

### 3. 反向代理配置（Nginx）
```nginx
server {
    listen 80;
    server_name api.example.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### 4. 进程管理（Systemd）
```ini
[Unit]
Description=FastAPI app
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/path/to/app
Environment="PATH=/path/to/app/.venv/bin"
ExecStart=/path/to/app/.venv/bin/gunicorn app.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000

[Install]
WantedBy=multi-user.target
```

## 📈 性能优化

1. **数据库优化**
   - 使用连接池
   - 添加适当的索引
   - 使用异步数据库驱动（asyncpg）

2. **缓存策略**
   - 使用 Redis 缓存热点数据
   - 实施 HTTP 缓存头
   - 使用 CDN 加速静态资源

3. **异步优化**
   - 使用异步函数处理 I/O 操作
   - 避免在异步函数中使用同步阻塞调用
   - 合理使用后台任务

## 🤝 贡献指南

欢迎贡献代码！请遵循以下步骤：

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add some amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建 Pull Request

### 代码规范

- 遵循 PEP 8 代码风格
- 添加适当的类型提示
- 编写单元测试
- 更新相关文档

## 📝 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 🙏 致谢

- [FastAPI](https://fastapi.tiangolo.com/) - 现代、快速的 Web 框架
- [Pydantic](https://pydantic-docs.helpmanual.io/) - 数据验证库
- [SQLAlchemy](https://www.sqlalchemy.org/) - SQL 工具包和 ORM
- [Alembic](https://alembic.sqlalchemy.org/) - 数据库迁移工具
- [uv](https://github.com/astral-sh/uv) - 极快的 Python 包管理器

## 💡 常见问题

### Q: 为什么选择 uv 而不是 pip？
A: uv 比 pip 快 10-100 倍，并且提供更好的依赖解析和锁文件支持。

### Q: 如何添加新的 API 端点？
A: 在 `src/app/api/v1/` 目录下创建新的路由文件，然后在 `main.py` 中注册路由。

### Q: 如何处理数据库迁移冲突？
A: 使用 `alembic merge` 命令合并冲突的迁移文件。

### Q: 生产环境应该使用什么数据库？
A: 推荐使用 PostgreSQL，它提供更好的性能和功能。

## 📞 联系方式

如有问题或建议，请通过以下方式联系：

- 提交 [Issue](https://github.com/yourusername/py-fast-web-frame/issues)
- 发送邮件至 your-email@example.com

---

⭐ 如果这个项目对你有帮助，请给个星标支持一下！