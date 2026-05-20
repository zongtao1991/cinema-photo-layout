import sys
from pathlib import Path
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates

sys.path.insert(0, str(Path(__file__).parent))

from config import settings
from routers import layout, upload, render


@asynccontextmanager
async def lifespan(app: FastAPI):
    from database import db
    print(f"📁 数据库路径: {db.db_path}")
    print(f"📂 上传目录: {settings.UPLOAD_DIR}")
    print(f"📂 输出目录: {settings.OUTPUT_DIR}")
    print("✅ 电影感叙事组图 - 自动排版生成引擎已启动!")
    yield


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="基于电影导演风格的叙事组图自动排版生成引擎",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

settings.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
settings.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

app.mount("/uploads", StaticFiles(directory=str(settings.UPLOAD_DIR)), name="uploads")
app.mount("/outputs", StaticFiles(directory=str(settings.OUTPUT_DIR)), name="outputs")

app.include_router(layout.router)
app.include_router(upload.router)
app.include_router(render.router)


@app.get("/")
async def root():
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "description": "基于电影导演风格的叙事组图自动排版生成引擎",
        "endpoints": {
            "layouts": "/api/layouts",
            "styles": "/api/styles",
            "mix-elements": "/api/mix-elements",
            "filters": "/api/filters",
            "upload": "/api/upload",
            "render": "/api/render",
            "docs": "/docs",
            "redoc": "/redoc"
        }
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "database": "connected",
        "storage": {
            "upload_dir_exists": settings.UPLOAD_DIR.exists(),
            "output_dir_exists": settings.OUTPUT_DIR.exists()
        }
    }


@app.get("/api/config")
async def get_system_config():
    return {
        "success": True,
        "config": {
            "max_upload_size": f"{settings.MAX_UPLOAD_SIZE / 1024 / 1024}MB",
            "allowed_extensions": settings.ALLOWED_EXTENSIONS,
            "default_output_width": settings.DEFAULT_OUTPUT_WIDTH,
            "default_output_quality": settings.DEFAULT_OUTPUT_QUALITY
        }
    }


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": str(exc),
            "detail": "服务器内部错误"
        }
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
