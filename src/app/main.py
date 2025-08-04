from fastapi import FastAPI

from app.api.v1 import hello

app = FastAPI(title="My FastAPI App")
app.include_router(hello.router, prefix="/v1")
