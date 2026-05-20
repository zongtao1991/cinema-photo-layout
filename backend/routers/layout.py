from typing import List, Optional, Dict, Any
from fastapi import APIRouter, HTTPException, Query, Body
from pydantic import BaseModel

from database import db
from config import LayoutConfig

router = APIRouter(prefix="/api", tags=["layout"])


class LayoutRequest(BaseModel):
    layout_id: str = "long"
    style_id: str = "default"
    filter_id: str = "none"
    mix_elements: List[str] = []
    custom_texts: Optional[List[Dict[str, str]]] = None
    config_override: Optional[Dict[str, Any]] = None


class LayoutResponse(BaseModel):
    success: bool
    layout_config: Dict[str, Any]
    style_config: Dict[str, Any]
    filter_config: Dict[str, Any]
    mix_elements: List[Dict[str, Any]]
    full_config: Dict[str, Any]


@router.get("/layouts")
async def get_all_layouts():
    layouts = db.get_all_layouts()
    return {
        "success": True,
        "count": len(layouts),
        "layouts": layouts
    }


@router.get("/layouts/{layout_id}")
async def get_layout(layout_id: str):
    layout = db.get_layout(layout_id)
    if not layout:
        raise HTTPException(status_code=404, detail=f"Layout '{layout_id}' not found")
    return {
        "success": True,
        "layout": layout
    }


@router.get("/styles")
async def get_all_styles():
    styles = db.get_all_styles()
    return {
        "success": True,
        "count": len(styles),
        "styles": styles
    }


@router.get("/styles/{style_id}")
async def get_style(style_id: str):
    style = db.get_style(style_id)
    if not style:
        raise HTTPException(status_code=404, detail=f"Style '{style_id}' not found")
    return {
        "success": True,
        "style": style
    }


@router.get("/mix-elements")
async def get_all_mix_elements():
    elements = db.get_all_mix_elements()
    return {
        "success": True,
        "count": len(elements),
        "elements": elements
    }


@router.get("/filters")
async def get_all_filters():
    filters = db.get_all_filters()
    return {
        "success": True,
        "count": len(filters),
        "filters": filters
    }


@router.post("/layout", response_model=LayoutResponse)
async def generate_layout_config(request: LayoutRequest = Body(...)):
    layout = db.get_layout(request.layout_id)
    if not layout:
        raise HTTPException(status_code=404, detail=f"Layout '{request.layout_id}' not found")
    
    style = db.get_style(request.style_id)
    if not style:
        raise HTTPException(status_code=404, detail=f"Style '{request.style_id}' not found")
    
    filter_config = db.get_filter(request.filter_id)
    if not filter_config:
        filter_config = {"id": "none", "name": "无滤镜", "filter_type": "none", "params": {}}
    
    mix_elements_config = []
    for mix_id in request.mix_elements:
        mix = db.get_mix_element(mix_id)
        if mix:
            mix_elements_config.append(mix)
    
    texts = request.custom_texts if request.custom_texts else layout.get('default_texts', [])
    
    full_config = {
        "layout": layout,
        "style": style,
        "filter": filter_config,
        "mix_elements": mix_elements_config,
        "texts": texts,
        "config_override": request.config_override or {}
    }
    
    return LayoutResponse(
        success=True,
        layout_config=layout,
        style_config=style,
        filter_config=filter_config,
        mix_elements=mix_elements_config,
        full_config=full_config
    )


@router.post("/layout/random")
async def generate_random_layout():
    import random
    
    layouts = db.get_all_layouts()
    styles = db.get_all_styles()
    filters = db.get_all_filters()
    mix_elements = db.get_all_mix_elements()
    
    random_layout = random.choice(layouts)
    random_style = random.choice(styles)
    random_filter = random.choice(filters)
    
    num_mix = random.randint(0, min(3, len(mix_elements)))
    random_mix = random.sample(mix_elements, num_mix) if num_mix > 0 else []
    
    full_config = {
        "layout": random_layout,
        "style": random_style,
        "filter": random_filter,
        "mix_elements": random_mix,
        "texts": random_layout.get('default_texts', [])
    }
    
    return {
        "success": True,
        "layout_id": random_layout.get('id'),
        "style_id": random_style.get('id'),
        "filter_id": random_filter.get('id'),
        "mix_element_ids": [m.get('id') for m in random_mix],
        "full_config": full_config
    }


@router.post("/projects")
async def save_project(project_data: Dict[str, Any]):
    project_id = db.save_project(project_data)
    return {
        "success": True,
        "project_id": project_id,
        "message": "Project saved successfully"
    }


@router.get("/projects/{project_id}")
async def get_project(project_id: int):
    project = db.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail=f"Project '{project_id}' not found")
    return {
        "success": True,
        "project": project
    }
