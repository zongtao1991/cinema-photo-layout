import os
import json
from pathlib import Path
from typing import List, Optional, Dict, Any
from fastapi import APIRouter, HTTPException, BackgroundTasks
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel

from config import settings
from database import db
from image_renderer import renderer, RenderConfig

router = APIRouter(prefix="/api", tags=["render"])


class RenderRequest(BaseModel):
    layout_id: str = "long"
    style_id: str = "default"
    filter_id: str = "none"
    mix_elements: List[str] = []
    photo_filenames: List[str] = []
    custom_texts: Optional[List[Dict[str, str]]] = None
    output_width: int = 1242
    quality: int = 95
    project_name: Optional[str] = None


class RenderProgress(BaseModel):
    task_id: str
    status: str
    progress: float
    message: str
    output_path: Optional[str] = None


active_tasks: Dict[str, RenderProgress] = {}


def process_render(task_id: str, request: RenderRequest):
    try:
        active_tasks[task_id] = RenderProgress(
            task_id=task_id,
            status="processing",
            progress=0.1,
            message="加载配置..."
        )
        
        layout = db.get_layout(request.layout_id)
        if not layout:
            active_tasks[task_id] = RenderProgress(
                task_id=task_id,
                status="failed",
                progress=0,
                message=f"Layout '{request.layout_id}' not found"
            )
            return
        
        style = db.get_style(request.style_id)
        if not style:
            style = db.get_style("default")
        
        filter_config = db.get_filter(request.filter_id)
        if not filter_config:
            filter_config = {"id": "none", "name": "无滤镜", "filter_type": "none", "params": {}}
        
        active_tasks[task_id] = RenderProgress(
            task_id=task_id,
            status="processing",
            progress=0.3,
            message="准备照片..."
        )
        
        photo_paths = []
        for filename in request.photo_filenames:
            file_path = settings.UPLOAD_DIR / filename
            if file_path.exists():
                photo_paths.append(str(file_path))
            else:
                photo_paths.append("")
        
        active_tasks[task_id] = RenderProgress(
            task_id=task_id,
            status="processing",
            progress=0.5,
            message="渲染图片..."
        )
        
        texts = request.custom_texts if request.custom_texts else layout.get('default_texts', [])
        
        config = RenderConfig(
            width=request.output_width,
            style=style,
            mix_elements=request.mix_elements,
            filter_config=filter_config,
            quality=request.quality
        )
        
        output_path = renderer.render(
            layout_type=request.layout_id,
            photos=photo_paths,
            texts=texts,
            config=config
        )
        
        active_tasks[task_id] = RenderProgress(
            task_id=task_id,
            status="completed",
            progress=1.0,
            message="渲染完成",
            output_path=str(output_path)
        )
        
        if request.project_name:
            db.save_project({
                "project_name": request.project_name,
                "layout_id": request.layout_id,
                "style_id": request.style_id,
                "filter_id": request.filter_id,
                "mix_elements": request.mix_elements,
                "photos": request.photo_filenames,
                "texts": texts
            })
        
    except Exception as e:
        active_tasks[task_id] = RenderProgress(
            task_id=task_id,
            status="failed",
            progress=0,
            message=f"渲染失败: {str(e)}"
        )


@router.post("/render")
async def render_image(request: RenderRequest, background_tasks: BackgroundTasks):
    import uuid
    task_id = uuid.uuid4().hex
    
    background_tasks.add_task(process_render, task_id, request)
    
    return {
        "success": True,
        "task_id": task_id,
        "message": "渲染任务已开始",
        "status_url": f"/api/render/status/{task_id}"
    }


@router.get("/render/status/{task_id}")
async def get_render_status(task_id: str):
    if task_id not in active_tasks:
        raise HTTPException(status_code=404, detail=f"Task '{task_id}' not found")
    
    task = active_tasks[task_id]
    
    response = {
        "success": True,
        "task_id": task.task_id,
        "status": task.status,
        "progress": task.progress,
        "message": task.message
    }
    
    if task.output_path:
        output_filename = Path(task.output_path).name
        response["download_url"] = f"/api/render/output/{output_filename}"
    
    return response


@router.post("/render/sync")
async def render_image_sync(request: RenderRequest):
    try:
        layout = db.get_layout(request.layout_id)
        if not layout:
            raise HTTPException(status_code=404, detail=f"Layout '{request.layout_id}' not found")
        
        style = db.get_style(request.style_id)
        if not style:
            style = db.get_style("default")
        
        filter_config = db.get_filter(request.filter_id)
        if not filter_config:
            filter_config = {"id": "none", "name": "无滤镜", "filter_type": "none", "params": {}}
        
        photo_paths = []
        for filename in request.photo_filenames:
            file_path = settings.UPLOAD_DIR / filename
            if file_path.exists():
                photo_paths.append(str(file_path))
            else:
                photo_paths.append("")
        
        texts = request.custom_texts if request.custom_texts else layout.get('default_texts', [])
        
        config = RenderConfig(
            width=request.output_width,
            style=style,
            mix_elements=request.mix_elements,
            filter_config=filter_config,
            quality=request.quality
        )
        
        output_path = renderer.render(
            layout_type=request.layout_id,
            photos=photo_paths,
            texts=texts,
            config=config
        )
        
        output_filename = output_path.name
        
        if request.project_name:
            db.save_project({
                "project_name": request.project_name,
                "layout_id": request.layout_id,
                "style_id": request.style_id,
                "filter_id": request.filter_id,
                "mix_elements": request.mix_elements,
                "photos": request.photo_filenames,
                "texts": texts
            })
        
        return {
            "success": True,
            "output_filename": output_filename,
            "download_url": f"/api/render/output/{output_filename}",
            "file_size": output_path.stat().st_size
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"渲染失败: {str(e)}")


@router.get("/render/output/{filename}")
async def download_rendered_image(filename: str):
    file_path = settings.OUTPUT_DIR / filename
    
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Rendered file not found")
    
    ext = filename.rsplit('.', 1)[1].lower() if '.' in filename else 'jpg'
    media_type = f"image/{ext}" if ext in ['jpg', 'jpeg', 'png', 'gif', 'webp'] else "application/octet-stream"
    
    return FileResponse(
        path=str(file_path),
        media_type=media_type,
        filename=filename
    )


@router.get("/render/outputs")
async def list_rendered_outputs():
    files = []
    for file_path in settings.OUTPUT_DIR.iterdir():
        if file_path.is_file() and file_path.suffix.lower() in ['.jpg', '.jpeg', '.png', '.webp', '.gif']:
            stat = file_path.stat()
            files.append({
                "filename": file_path.name,
                "size": stat.st_size,
                "created_at": stat.st_ctime,
                "download_url": f"/api/render/output/{file_path.name}"
            })
    
    files.sort(key=lambda x: x['created_at'], reverse=True)
    
    return {
        "success": True,
        "count": len(files),
        "files": files
    }


@router.delete("/render/output/{filename}")
async def delete_rendered_output(filename: str):
    file_path = settings.OUTPUT_DIR / filename
    
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found")
    
    try:
        file_path.unlink()
        return {
            "success": True,
            "message": f"Output file '{filename}' deleted successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Delete failed: {str(e)}")


@router.post("/render/clear-outputs")
async def clear_all_outputs():
    deleted_count = 0
    for file_path in settings.OUTPUT_DIR.iterdir():
        if file_path.is_file():
            try:
                file_path.unlink()
                deleted_count += 1
            except Exception:
                pass
    
    return {
        "success": True,
        "message": f"Cleared {deleted_count} output files",
        "deleted_count": deleted_count
    }


@router.post("/render/preview-config")
async def preview_render_config(request: RenderRequest):
    layout = db.get_layout(request.layout_id)
    if not layout:
        raise HTTPException(status_code=404, detail=f"Layout '{request.layout_id}' not found")
    
    style = db.get_style(request.style_id)
    if not style:
        style = db.get_style("default")
    
    filter_config = db.get_filter(request.filter_id)
    if not filter_config:
        filter_config = {"id": "none", "name": "无滤镜", "filter_type": "none", "params": {}}
    
    mix_configs = []
    for mix_id in request.mix_elements:
        mix = db.get_mix_element(mix_id)
        if mix:
            mix_configs.append(mix)
    
    texts = request.custom_texts if request.custom_texts else layout.get('default_texts', [])
    
    estimated_height = sum(s.get('height', 700) for s in layout.get('sections', []))
    
    return {
        "success": True,
        "preview": {
            "layout": {
                "id": layout.get('id'),
                "name": layout.get('name'),
                "sections_count": len(layout.get('sections', [])),
                "estimated_size": f"{request.output_width} × {estimated_height}"
            },
            "style": {
                "id": style.get('id'),
                "name": style.get('name'),
                "accent_color": style.get('accent_color'),
                "bg_color": style.get('bg_color')
            },
            "filter": filter_config,
            "mix_elements": mix_configs,
            "photos_count": len(request.photo_filenames),
            "texts_count": len(texts),
            "output_quality": request.quality
        }
    }
