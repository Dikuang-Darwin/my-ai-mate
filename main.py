from fastapi import FastAPI
from datetime import datetime
from typing import Dict

app = FastAPI(
    title="My AI Mate API",
    description="AI助手API服务",
    version="1.0.0"
)


@app.get("/health")
async def health_check() -> Dict[str, str]:
    """
    健康检查端点
    返回服务状态信息
    """
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "my_ai_mate"
    }


@app.get("/")
async def root():
    """
    根路径
    """
    return {
        "message": "Welcome to My AI Mate API",
        "docs": "/docs",
        "health": "/health"
    }

