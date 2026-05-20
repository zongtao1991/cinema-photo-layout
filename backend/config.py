import os
from pathlib import Path
from typing import List, Dict, Any
from pydantic import BaseModel
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "Cinematic Layout Engine"
    APP_VERSION: str = "2.0.0"
    DEBUG: bool = True
    
    UPLOAD_DIR: Path = Path(__file__).parent / "uploads"
    OUTPUT_DIR: Path = Path(__file__).parent / "outputs"
    DATA_DIR: Path = Path(__file__).parent / "data"
    
    MAX_UPLOAD_SIZE: int = 50 * 1024 * 1024
    ALLOWED_EXTENSIONS: List[str] = ["jpg", "jpeg", "png", "webp", "gif"]
    
    DEFAULT_OUTPUT_WIDTH: int = 1242
    DEFAULT_OUTPUT_QUALITY: int = 95
    
    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
        "*"
    ]
    
    class Config:
        env_file = ".env"


settings = Settings()

settings.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
settings.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
settings.DATA_DIR.mkdir(parents=True, exist_ok=True)


class LayoutConfig(BaseModel):
    id: str
    name: str
    description: str
    platforms: List[str]
    width: int
    sections: List[Dict[str, Any]]
    default_texts: List[Dict[str, str]]


class StylePreset(BaseModel):
    id: str
    name: str
    description: str
    accent_color: str
    bg_color: str
    text_color: str
    gradient_colors: List[str]
    font_config: Dict[str, Any]


class MixElement(BaseModel):
    id: str
    name: str
    description: str
    css_class: str
    params: Dict[str, Any] = {}


class FilterPreset(BaseModel):
    id: str
    name: str
    description: str
    filter_type: str
    params: Dict[str, float]


LAYOUTS_DATA: List[Dict] = [
    {
        "id": "long",
        "name": "长图滚动",
        "description": "经典竖版长图，分屏图文交替",
        "platforms": ["小红书", "Instagram Story"],
        "width": 1242,
        "sections": [
            {"type": "cover", "height": 900, "photo_slot": True, "text_position": "bottom"},
            {"type": "split", "height": 700, "photo_slot": True, "text_position": "right"},
            {"type": "split", "height": 700, "photo_slot": True, "text_position": "left"},
            {"type": "climax", "height": 1000, "photo_slot": True, "text_position": "bottom"},
            {"type": "finale", "height": 1100, "photo_slot": True, "text_position": "center"}
        ],
        "default_texts": [
            {"zh": "所有故事开始之前，先是一片沉默的地理。", "en": "Before every story, there is geography holding its breath."},
            {"zh": "系统日志里不会记录这种事——指尖碰到冷玻璃的那零点三秒。", "en": "No system logs this — the 0.3 seconds a fingertip meets cold glass."},
            {"zh": "她走进画面的方式，像一次没有回滚计划的部署。", "en": "She entered the frame like a deployment with no rollback plan."},
            {"zh": "瞳孔是唯一不支持灰度发布的器官。要亮，就全亮了。", "en": "The pupil is the one organ that doesn't support canary release. When it lights up, it's all in."},
            {"zh": "同一条街。所有像素未变，但观测者已经不是同一个进程。", "en": "Same street. Every pixel unchanged, yet the observer is no longer the same process."}
        ]
    },
    {
        "id": "grid",
        "name": "九宫格",
        "description": "3×3 网格，图文交错排列",
        "platforms": ["微博", "朋友圈", "Instagram"],
        "width": 1080,
        "sections": [
            {"type": "grid_cell", "row": 0, "col": 0, "content": "photo"},
            {"type": "grid_cell", "row": 0, "col": 1, "content": "text"},
            {"type": "grid_cell", "row": 0, "col": 2, "content": "photo"},
            {"type": "grid_cell", "row": 1, "col": 0, "content": "text"},
            {"type": "grid_cell", "row": 1, "col": 1, "content": "photo"},
            {"type": "grid_cell", "row": 1, "col": 2, "content": "text"},
            {"type": "grid_cell", "row": 2, "col": 0, "content": "photo"},
            {"type": "grid_cell", "row": 2, "col": 1, "content": "text"},
            {"type": "grid_cell", "row": 2, "col": 2, "content": "photo"}
        ],
        "default_texts": [
            {"zh": "所有故事开始之前，先是一片沉默的地理。", "en": "Before every story, there is geography holding its breath."},
            {"zh": "指尖碰到冷玻璃的那零点三秒。", "en": "The 0.3 seconds a fingertip meets cold glass."},
            {"zh": "一次没有回滚计划的部署。", "en": "A deployment with no rollback plan."},
            {"zh": "要亮，就全亮了。", "en": "When it lights up, it's all in."}
        ]
    },
    {
        "id": "carousel",
        "name": "IG轮播",
        "description": "1:1 正方形多图轮播",
        "platforms": ["Instagram"],
        "width": 1080,
        "sections": [
            {"type": "slide", "content": "cover", "aspect_ratio": "1:1"},
            {"type": "slide", "content": "photo", "aspect_ratio": "1:1"},
            {"type": "slide", "content": "text_photo", "aspect_ratio": "1:1"},
            {"type": "slide", "content": "photo", "aspect_ratio": "1:1"},
            {"type": "slide", "content": "text_photo", "aspect_ratio": "1:1"},
            {"type": "slide", "content": "photo", "aspect_ratio": "1:1"},
            {"type": "slide", "content": "end", "aspect_ratio": "1:1"}
        ],
        "default_texts": [
            {"zh": "电影感叙事组图", "en": "Cinematic Montage — 5 Frames, 1 Story"},
            {"zh": "系统日志里不会记录这种事——指尖碰到冷玻璃的那零点三秒。", "en": "No system logs this — the 0.3 seconds a fingertip meets cold glass."},
            {"zh": "瞳孔是唯一不支持灰度发布的器官。要亮，就全亮了。", "en": "The pupil is the one organ that doesn't support canary release."},
            {"zh": "同一条街。所有像素未变，但观测者已经不是同一个进程。", "en": "Same street. Every pixel unchanged, yet the observer is no longer the same process."}
        ]
    },
    {
        "id": "film",
        "name": "电影胶片风格",
        "description": "35mm 胶片风格，带齿孔和时间码",
        "platforms": ["电影感叙事", "作品集"],
        "width": 1242,
        "sections": [
            {"type": "film_frame", "height": 700, "timecode": "00:00:03", "label": "ESTABLISHING"},
            {"type": "film_frame", "height": 700, "timecode": "00:00:12", "label": "CLOSE-UP"},
            {"type": "film_frame", "height": 700, "timecode": "00:00:24", "label": "MEDIUM SHOT"},
            {"type": "film_frame", "height": 700, "timecode": "00:00:36", "label": "EXTREME CLOSE-UP"},
            {"type": "film_frame", "height": 700, "timecode": "00:00:48", "label": "FINAL SHOT"}
        ],
        "default_texts": [
            {"zh": "所有故事开始之前，先是一片沉默的地理。", "en": "Before every story, there is geography holding its breath."},
            {"zh": "系统日志里不会记录这种事——指尖碰到冷玻璃的那零点三秒。", "en": "No system logs this — the 0.3 seconds a fingertip meets cold glass."},
            {"zh": "她走进画面的方式，像一次没有回滚计划的部署。", "en": "She entered the frame like a deployment with no rollback plan."},
            {"zh": "瞳孔是唯一不支持灰度发布的器官。要亮，就全亮了。", "en": "The pupil is the one organ that doesn't support canary release. When it lights up, it's all in."},
            {"zh": "同一条街。所有像素未变，但观测者已经不是同一个进程。", "en": "Same street. Every pixel unchanged, yet the observer is no longer the same process."}
        ]
    },
    {
        "id": "diagonal",
        "name": "对角线分割",
        "description": "动态对角线切分，视觉冲击力强",
        "platforms": ["创意海报", "产品展示"],
        "width": 1242,
        "sections": [
            {"type": "diagonal", "height": 800, "photo_side": "left", "text_side": "right"},
            {"type": "diagonal", "height": 800, "photo_side": "right", "text_side": "left"},
            {"type": "diagonal", "height": 800, "photo_side": "left", "text_side": "right"},
            {"type": "diagonal", "height": 800, "photo_side": "right", "text_side": "left"},
            {"type": "diagonal", "height": 800, "photo_side": "left", "text_side": "right"}
        ],
        "default_texts": [
            {"zh": "所有故事开始之前，先是一片沉默的地理。", "en": "Before every story, there is geography holding its breath."},
            {"zh": "系统日志里不会记录这种事——指尖碰到冷玻璃的那零点三秒。", "en": "No system logs this — the 0.3 seconds a fingertip meets cold glass."},
            {"zh": "她走进画面的方式，像一次没有回滚计划的部署。", "en": "She entered the frame like a deployment with no rollback plan."},
            {"zh": "瞳孔是唯一不支持灰度发布的器官。要亮，就全亮了。", "en": "The pupil is the one organ that doesn't support canary release. When it lights up, it's all in."},
            {"zh": "同一条街。所有像素未变，但观测者已经不是同一个进程。", "en": "Same street. Every pixel unchanged, yet the observer is no longer the same process."}
        ]
    },
    {
        "id": "focus",
        "name": "中心焦点",
        "description": "层次化聚焦设计，虚实结合",
        "platforms": ["人物写真", "重点突出"],
        "width": 1242,
        "sections": [
            {"type": "background", "height": 400, "blur": 4},
            {"type": "focus_center", "height": 900, "focus_ratio": 0.7},
            {"type": "background", "height": 400, "blur": 4},
            {"type": "focus_center", "height": 900, "focus_ratio": 0.7},
            {"type": "background", "height": 400, "blur": 4}
        ],
        "default_texts": [
            {"zh": "所有故事开始之前，先是一片沉默的地理。", "en": "Before every story, there is geography holding its breath."},
            {"zh": "瞳孔是唯一不支持灰度发布的器官。要亮，就全亮了。", "en": "The pupil is the one organ that doesn't support canary release."}
        ]
    },
    {
        "id": "masonry",
        "name": "瀑布流",
        "description": "不规则网格，错落有致",
        "platforms": ["Pinterest 风格", "作品集"],
        "width": 1242,
        "sections": [
            {"type": "masonry_item", "width_ratio": 1, "height_ratio": 2, "content": "photo"},
            {"type": "masonry_item", "width_ratio": 1, "height_ratio": 1, "content": "photo"},
            {"type": "masonry_item", "width_ratio": 1, "height_ratio": 1, "content": "photo"},
            {"type": "masonry_item", "width_ratio": 2, "height_ratio": 1, "content": "photo"},
            {"type": "masonry_item", "width_ratio": 1, "height_ratio": 1, "content": "photo"},
            {"type": "masonry_item", "width_ratio": 1, "height_ratio": 2, "content": "photo"}
        ],
        "default_texts": [
            {"zh": "所有故事开始之前", "en": "Before every story"},
            {"zh": "指尖碰到冷玻璃", "en": "A fingertip meets cold glass"},
            {"zh": "没有回滚计划的部署", "en": "Deployment with no rollback"},
            {"zh": "瞳孔是唯一不支持灰度发布的器官。要亮，就全亮了。", "en": "The pupil is the one organ that doesn't support canary release."}
        ]
    },
    {
        "id": "timeline",
        "name": "时间线",
        "description": "左右交错时间轴叙事",
        "platforms": ["故事讲述", "成长记录"],
        "width": 1242,
        "sections": [
            {"type": "timeline_item", "side": "left", "timecode": "00:00:03"},
            {"type": "timeline_item", "side": "right", "timecode": "00:00:12"},
            {"type": "timeline_item", "side": "left", "timecode": "00:00:24"},
            {"type": "timeline_item", "side": "right", "timecode": "00:00:36"},
            {"type": "timeline_item", "side": "left", "timecode": "00:00:48"}
        ],
        "default_texts": [
            {"zh": "所有故事开始之前，先是一片沉默的地理。", "en": "Before every story, there is geography holding its breath."},
            {"zh": "系统日志里不会记录这种事——指尖碰到冷玻璃的那零点三秒。", "en": "No system logs this — the 0.3 seconds a fingertip meets cold glass."},
            {"zh": "她走进画面的方式，像一次没有回滚计划的部署。", "en": "She entered the frame like a deployment with no rollback plan."},
            {"zh": "瞳孔是唯一不支持灰度发布的器官。要亮，就全亮了。", "en": "The pupil is the one organ that doesn't support canary release. When it lights up, it's all in."},
            {"zh": "同一条街。所有像素未变，但观测者已经不是同一个进程。", "en": "Same street. Every pixel unchanged, yet the observer is no longer the same process."}
        ]
    },
    {
        "id": "split",
        "name": "分屏多画面",
        "description": "2/3/4 分屏对比",
        "platforms": ["Before/After", "多图对比"],
        "width": 1242,
        "sections": [
            {"type": "split_2", "height": 621, "labels": ["BEFORE", "AFTER"]},
            {"type": "split_3", "height": 414, "labels": ["CLOSE-UP", "MEDIUM", "EMOTION"]},
            {"type": "split_4", "height": 621, "labels": ["", "", "", ""]}
        ],
        "default_texts": [
            {"zh": "之前", "en": "Before"},
            {"zh": "之后", "en": "After"}
        ]
    },
    {
        "id": "mosaic",
        "name": "马赛克拼图",
        "description": "复杂网格组合，主次分明",
        "platforms": ["创意拼贴", "封面设计"],
        "width": 1242,
        "sections": [
            {"type": "mosaic_cell", "col": 0, "row": 0, "colspan": 1, "rowspan": 1, "content": "photo"},
            {"type": "mosaic_cell", "col": 1, "row": 0, "colspan": 2, "rowspan": 1, "content": "photo"},
            {"type": "mosaic_cell", "col": 3, "row": 0, "colspan": 1, "rowspan": 1, "content": "photo"},
            {"type": "mosaic_cell", "col": 4, "row": 0, "colspan": 1, "rowspan": 2, "content": "photo"},
            {"type": "mosaic_cell", "col": 5, "row": 0, "colspan": 1, "rowspan": 1, "content": "photo"},
            {"type": "mosaic_cell", "col": 0, "row": 1, "colspan": 1, "rowspan": 2, "content": "photo"},
            {"type": "mosaic_cell", "col": 1, "row": 1, "colspan": 3, "rowspan": 2, "content": "hero"},
            {"type": "mosaic_cell", "col": 5, "row": 1, "colspan": 1, "rowspan": 1, "content": "photo"},
            {"type": "mosaic_cell", "col": 1, "row": 3, "colspan": 2, "rowspan": 1, "content": "photo"},
            {"type": "mosaic_cell", "col": 3, "row": 3, "colspan": 1, "rowspan": 1, "content": "photo"},
            {"type": "mosaic_cell", "col": 4, "row": 2, "colspan": 2, "rowspan": 2, "content": "photo"}
        ],
        "default_texts": [
            {"zh": "所有故事开始之前", "en": "Before every story begins"},
            {"zh": "同一条街，不同的观测者", "en": "Same street, different observer"}
        ]
    }
]

STYLES_DATA: List[Dict] = [
    {
        "id": "default",
        "name": "经典电影感",
        "description": "温暖金色调，深邃层次",
        "accent_color": "#c4a882",
        "bg_color": "#0a0a0a",
        "text_color": "#e8e4df",
        "gradient_colors": ["#2a3540", "#1a2028", "#0f1318"],
        "font_config": {
            "zh_font": "Noto Serif SC",
            "en_font": "Playfair Display",
            "mono_font": "JetBrains Mono"
        }
    },
    {
        "id": "wes",
        "name": "韦斯·安德森",
        "description": "高饱和对比色，对称构图",
        "accent_color": "#ff6b6b",
        "bg_color": "#1a1a2e",
        "text_color": "#ffeaa7",
        "gradient_colors": ["#ff6b6b", "#4ecdc4", "#45b7d1"],
        "font_config": {
            "zh_font": "Noto Serif SC",
            "en_font": "Playfair Display",
            "mono_font": "JetBrains Mono"
        }
    },
    {
        "id": "nolan",
        "name": "克里斯托弗·诺兰",
        "description": "冷峻蓝灰调，暗黑层次",
        "accent_color": "#4a90a4",
        "bg_color": "#050505",
        "text_color": "#b8c5d6",
        "gradient_colors": ["#1a1f2e", "#0d1117", "#010409"],
        "font_config": {
            "zh_font": "Noto Serif SC",
            "en_font": "Playfair Display",
            "mono_font": "JetBrains Mono"
        }
    },
    {
        "id": "wong",
        "name": "王家卫",
        "description": "朦胧暖调，复古怀旧",
        "accent_color": "#e8b4b8",
        "bg_color": "#1a0a1a",
        "text_color": "#f5e6e8",
        "gradient_colors": ["#4a1942", "#2d1b2e", "#1a0a1a"],
        "font_config": {
            "zh_font": "Noto Serif SC",
            "en_font": "Playfair Display",
            "mono_font": "JetBrains Mono"
        }
    },
    {
        "id": "kubrick",
        "name": "斯坦利·库布里克",
        "description": "冷酷几何，红色强调",
        "accent_color": "#e74c3c",
        "bg_color": "#0a0a0a",
        "text_color": "#ecf0f1",
        "gradient_colors": ["#2c3e50", "#1a252f", "#0a0a0a"],
        "font_config": {
            "zh_font": "Noto Serif SC",
            "en_font": "Playfair Display",
            "mono_font": "JetBrains Mono"
        }
    },
    {
        "id": "miyazaki",
        "name": "宫崎骏",
        "description": "自然绿色调，温暖治愈",
        "accent_color": "#52b788",
        "bg_color": "#0d1b0d",
        "text_color": "#d8f3dc",
        "gradient_colors": ["#2d6a4f", "#40916c", "#52b788"],
        "font_config": {
            "zh_font": "Noto Serif SC",
            "en_font": "Playfair Display",
            "mono_font": "JetBrains Mono"
        }
    }
]

MIX_ELEMENTS_DATA: List[Dict] = [
    {"id": "grain", "name": "电影颗粒", "description": "添加胶片颗粒质感", "css_class": "mix-grain", "params": {"intensity": 0.4}},
    {"id": "vignette", "name": "暗角", "description": "边缘渐变变暗，聚焦中心", "css_class": "mix-vignette", "params": {"intensity": 0.6}},
    {"id": "light-leak", "name": "漏光", "description": "模拟胶片漏光的彩色渐变", "css_class": "mix-light-leak", "params": {"intensity": 0.3}},
    {"id": "border", "name": "边框", "description": "细金色边框", "css_class": "mix-border", "params": {"width": 2}},
    {"id": "border-thick", "name": "粗边框", "description": "粗金色边框", "css_class": "mix-border-thick", "params": {"width": 4}},
    {"id": "border-double", "name": "双边框", "description": "双层金色边框", "css_class": "mix-border-double", "params": {"width": 3}},
    {"id": "text-overlay", "name": "文字渐变", "description": "文字区域添加渐变背景", "css_class": "mix-text-overlay", "params": {}},
    {"id": "text-box", "name": "文字底框", "description": "文字添加半透明黑底", "css_class": "mix-text-box", "params": {}}
]

FILTERS_DATA: List[Dict] = [
    {"id": "none", "name": "无滤镜", "description": "原始色彩", "filter_type": "none", "params": {}},
    {"id": "warm", "name": "暖色调", "description": "增加温暖感和饱和度", "filter_type": "warm", "params": {"sepia": 0.2, "saturation": 1.2, "contrast": 1.05}},
    {"id": "cool", "name": "冷色调", "description": "偏蓝调，冷静氛围", "filter_type": "cool", "params": {"hue_rotate": 20, "saturation": 0.9, "contrast": 1.05}},
    {"id": "sepia", "name": "复古棕", "description": "sepia 怀旧效果", "filter_type": "sepia", "params": {"sepia": 0.4, "contrast": 1.1}},
    {"id": "noir", "name": "黑白 Noir", "description": "高对比黑白，电影感", "filter_type": "noir", "params": {"grayscale": 1.0, "contrast": 1.2}}
]
