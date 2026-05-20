# 电影感叙事组图 - 自动排版生成引擎

## Cinematic Layout Engine v2.0

一个基于电影导演风格的叙事组图自动排版生成引擎。支持多种布局主题、导演风格预设、色调滤镜和 Mix 融合元素，让你能够快速生成具有电影质感的社交媒体图片排版。

---

## 目录

- [功能特性](#功能特性)
- [快速开始](#快速开始)
- [布局主题](#布局主题)
- [导演风格预设](#导演风格预设)
- [色调滤镜](#色调滤镜)
- [Mix 融合元素](#mix-融合元素)
- [使用指南](#使用指南)
- [架构说明](#架构说明)
- [自定义扩展](#自定义扩展)
- [浏览器兼容性](#浏览器兼容性)
- [更新日志](#更新日志)

---

## 功能特性

### 🎬 10+ 布局主题

从经典社交媒体布局到创意电影风格，满足各种发布场景：

| 布局 | 描述 | 适用平台 |
|------|------|----------|
| **长图滚动** | 经典竖版长图，分屏图文交替 | 小红书、Instagram Story |
| **九宫格** | 3×3 网格，图文交错排列 | 微博、朋友圈、Instagram |
| **IG 轮播** | 1:1 正方形多图轮播 | Instagram 轮播帖 |
| **电影胶片** | 35mm 胶片风格，带齿孔和时间码 | 电影感叙事、作品集 |
| **对角线分割** | 动态对角线切分，视觉冲击力强 | 创意海报、产品展示 |
| **中心焦点** | 层次化聚焦设计，虚实结合 | 人物写真、重点突出 |
| **瀑布流** | 不规则网格，错落有致 | Pinterest 风格、作品集 |
| **时间线** | 左右交错时间轴叙事 | 故事讲述、成长记录 |
| **分屏多画面** | 2/3/4 分屏对比 | Before/After、多图对比 |
| **马赛克拼图** | 复杂网格组合，主次分明 | 创意拼贴、封面设计 |

### 🎨 6 大导演风格预设

一键切换不同电影大师的视觉语言：

| 风格 | 特点 | 代表作品 |
|------|------|----------|
| **经典电影感** | 温暖金色调，深邃层次 | 传统电影美学 |
| **韦斯·安德森** | 高饱和对比色，对称构图 | 《布达佩斯大饭店》 |
| **克里斯托弗·诺兰** | 冷峻蓝灰调，暗黑层次 | 《盗梦空间》《星际穿越》 |
| **王家卫** | 朦胧暖调，复古怀旧 | 《重庆森林》《花样年华》 |
| **斯坦利·库布里克** | 冷酷几何，红色强调 | 《发条橙》《闪灵》 |
| **宫崎骏** | 自然绿色调，温暖治愈 | 《千与千寻》《龙猫》 |

### 🌈 5 种色调滤镜

| 滤镜 | 效果 |
|------|------|
| **无滤镜** | 原始色彩 |
| **暖色调** | 增加温暖感和饱和度 |
| **冷色调** | 偏蓝调，冷静氛围 |
| **复古棕** |  sepia 怀旧效果 |
| **黑白 Noir** | 高对比黑白，电影感 |

### ✨ 8 种 Mix 融合元素

可组合使用的视觉效果：

| 元素 | 效果 |
|------|------|
| **电影颗粒** | 添加胶片颗粒质感 |
| **暗角** | 边缘渐变变暗，聚焦中心 |
| **漏光** | 模拟胶片漏光的彩色渐变 |
| **边框** | 细金色边框 |
| **粗边框** | 粗金色边框 |
| **双边框** | 双层金色边框 |
| **文字渐变** | 文字区域添加渐变背景 |
| **文字底框** | 文字添加半透明黑底 |

---

## 快速开始

### 方式一：纯前端模式（简单预览）

直接打开 `index.html` 文件即可体验前端预览功能：

1. 下载或克隆项目
2. 双击打开 `index.html` 文件
3. 即可在浏览器中使用

或使用本地 Web 服务器：

```bash
cd cinema-photo-layout
python -m http.server 8080
```

然后访问 `http://localhost:8080`

### 方式二：完整后端模式（推荐）

完整模式支持图片上传、高分辨率渲染、数据存储等功能。

**步骤 1：安装依赖**

```bash
cd cinema-photo-layout
pip install -r requirements.txt
```

**步骤 2：启动后端服务器**

```bash
cd backend
python main.py
```

或使用 uvicorn：

```bash
cd cinema-photo-layout
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

**步骤 3：访问应用**

- 前端界面: `http://localhost:8000` 或直接打开 `index.html`
- API 文档: `http://localhost:8000/docs` (Swagger UI)
- API 文档: `http://localhost:8000/redoc` (ReDoc)

**端口说明**：
- 后端默认端口: `8000`
- 前端访问时，如果后端运行在 `8000` 端口，前端 JavaScript 会自动连接

---

## 使用指南

### 界面概览

页面顶部是**固定的控制面板**（sticky），包含：

1. **布局主题** - 选择 10+ 种排版方式
2. **导演风格** - 应用 6 种预设色彩方案
3. **色调滤镜** - 添加额外滤镜效果
4. **Mix 融合元素** - 组合多种视觉效果
5. **随机生成** - 一键随机组合所有选项
6. **应用配置** - 确认应用当前选择

### 工作流程

1. **选择布局主题** - 根据发布平台选择合适的布局
2. **应用导演风格** - 选择想要的整体视觉调性
3. **添加滤镜** - 可选，调整色彩氛围
4. **启用 Mix 元素** - 按需添加边框、颗粒、暗角等
5. **替换图片** - 将渐变占位符替换为实际照片

### 替换照片

当前设计使用渐变色作为占位符。实际使用时：

1. 找到 `photo-slot` 类的元素
2. 将背景渐变替换为实际图片：

```css
/* 从 */
.photo-slot {
  background: linear-gradient(...);
}

/* 改为 */
.photo-slot {
  background: url('your-image.jpg') center/cover no-repeat;
}
```

或使用内联样式：

```html
<div class="photo-slot" style="background: url('photo.jpg') center/cover no-repeat;">
```

---

## 架构说明

### 项目结构

```
cinema-photo-layout/
├── index.html              # 前端主文件（HTML/CSS/JS）
├── requirements.txt        # Python 依赖
├── README.md               # 项目文档
└── backend/                # 后端代码
    ├── main.py             # FastAPI 应用入口
    ├── config.py           # 配置管理（布局、风格、Mix 元素数据）
    ├── database.py         # SQLite 数据库管理
    ├── image_renderer.py   # Pillow 图片渲染引擎
    ├── routers/            # API 路由
    │   ├── __init__.py
    │   ├── layout.py       # 布局配置 API
    │   ├── upload.py       # 文件上传 API
    │   └── render.py       # 图片渲染 API
    ├── data/               # 数据库文件目录（自动创建）
    ├── uploads/            # 用户上传图片（自动创建）
    └── outputs/            # 渲染输出图片（自动创建）
```

### 前后端架构

```
┌─────────────────────────────────────────────────────────────┐
│                        前端 (index.html)                      │
├─────────────────────────────────────────────────────────────┤
│  LayoutEngine        │  APIClient        │  UploadManager  │
│  (前端预览引擎)      │  (API 客户端)     │  (上传管理)     │
├─────────────────────────────────────────────────────────────┤
│                    ↓ Fetch API / AJAX ↓                      │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    后端 (FastAPI + Python)                   │
├─────────────────────────────────────────────────────────────┤
│  /api/layout/*    │  /api/upload/*    │  /api/render/*    │
│  (配置管理)       │  (文件上传)       │  (图片渲染)       │
├─────────────────────────────────────────────────────────────┤
│  Config        │  Database      │  ImageRenderer           │
│  (配置数据)    │  (SQLite)      │  (Pillow 合成)           │
├─────────────────────────────────────────────────────────────┤
│  uploads/    │  outputs/    │  data/layout_engine.db       │
│  (上传图片)  │  (渲染输出)  │  (数据库)                      │
└─────────────────────────────────────────────────────────────┘
```

### 核心引擎

`LayoutEngine` 是整个系统的核心，位于 `<script>` 标签中：

```javascript
const LayoutEngine = {
  currentConfig: { ... },    // 当前配置状态
  layoutTitles: { ... },     // 布局名称映射
  stylePresets: { ... },     // 导演风格预设
  filterClasses: { ... },    // 滤镜类名
  mixClasses: { ... },       // Mix 元素类名
  
  // 核心方法
  init(),              // 初始化
  applyConfig(),       // 应用完整配置
  applyLayout(),       // 切换布局
  applyStyle(),        // 应用风格
  applyFilter(),       // 应用滤镜
  applyMixElements(),  // 应用 Mix 元素
  randomize(),         // 随机生成
}
```

### CSS 变量系统

使用 CSS 变量实现主题切换：

```css
:root {
  --accent: #c4a882;      /* 强调色 */
  --bg: #0a0a0a;          /* 背景色 */
  --text-zh: #e8e4df;     /* 中文文本色 */
  --divider: rgba(...);   /* 分隔线色 */
}
```

JavaScript 动态修改这些变量来实现风格切换。

### 响应式设计

布局已针对多种设备优化：

- **桌面端** (≥1300px): 完整布局
- **平板端** (768px-1300px): 自适应调整
- **移动端** (<768px): 单列布局

---

## API 接口说明

后端提供完整的 RESTful API 接口，自动生成 Swagger/OpenAPI 文档。

启动后端后访问：
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### 配置管理 API

#### 获取所有布局
```http
GET /api/layouts
```

响应示例：
```json
{
  "success": true,
  "data": [
    {
      "id": "long",
      "name": "长图滚动",
      "description": "经典竖版长图，分屏图文交替",
      "width": 1242,
      "sections": [...]
    }
  ]
}
```

#### 获取所有风格
```http
GET /api/styles
```

#### 获取所有 Mix 元素
```http
GET /api/mix-elements
```

#### 获取所有滤镜
```http
GET /api/filters
```

#### 生成排版配置
```http
POST /api/layout
Content-Type: application/json

{
  "layout_id": "long",
  "style_id": "nolan",
  "filter_id": "warm",
  "mix_elements": ["grain", "vignette"]
}
```

#### 随机生成配置
```http
POST /api/layout/random
```

---

### 文件上传 API

#### 单文件上传
```http
POST /api/upload
Content-Type: multipart/form-data

file: [image file]
```

响应示例：
```json
{
  "success": true,
  "data": {
    "filename": "a1b2c3d4-photo.jpg",
    "original_name": "my-photo.jpg",
    "file_size": 2456789,
    "content_type": "image/jpeg",
    "url": "http://localhost:8000/uploads/a1b2c3d4-photo.jpg"
  }
}
```

#### 批量上传
```http
POST /api/upload/batch
Content-Type: multipart/form-data

files: [image1.jpg]
files: [image2.jpg]
```

#### 获取上传文件列表
```http
GET /api/uploads
```

#### 删除上传文件
```http
DELETE /api/uploads/{filename}
```

---

### 图片渲染 API

#### 同步渲染（适合简单布局）
```http
POST /api/render/sync
Content-Type: application/json

{
  "layout_id": "long",
  "style_id": "nolan",
  "filter_id": "warm",
  "mix_elements": ["grain", "vignette"],
  "photos": ["photo1.jpg", "photo2.jpg"],
  "texts": [
    {"zh": "中文文案", "en": "English text"}
  ],
  "output_width": 1242,
  "output_quality": 95
}
```

响应示例：
```json
{
  "success": true,
  "data": {
    "output_filename": "render-abcd1234.jpg",
    "width": 1242,
    "height": 4500,
    "file_size": 3245678,
    "download_url": "http://localhost:8000/outputs/render-abcd1234.jpg"
  }
}
```

#### 异步渲染（适合复杂布局）
```http
POST /api/render
Content-Type: application/json

{
  "layout_id": "long",
  "style_id": "nolan",
  "photos": ["photo1.jpg", "photo2.jpg"],
  "texts": [...]
}
```

响应示例：
```json
{
  "success": true,
  "data": {
    "task_id": "task-88e7d3c2",
    "status": "pending",
    "check_status_url": "http://localhost:8000/api/render/status/task-88e7d3c2"
  }
}
```

#### 检查渲染状态
```http
GET /api/render/status/{task_id}
```

响应示例：
```json
{
  "success": true,
  "data": {
    "task_id": "task-88e7d3c2",
    "status": "completed",
    "progress": 100,
    "message": "渲染完成",
    "result": {
      "output_filename": "render-abcd1234.jpg",
      "download_url": "http://localhost:8000/outputs/render-abcd1234.jpg"
    }
  }
}
```

---

### 项目管理 API

#### 保存项目
```http
POST /api/projects
Content-Type: application/json

{
  "project_name": "我的电影感组图",
  "layout_id": "long",
  "style_id": "nolan",
  "photos": ["photo1.jpg"],
  "texts": [...]
}
```

#### 获取项目
```http
GET /api/projects/{project_id}
```

---

## 自定义扩展

### 添加新布局

1. 在 HTML 中添加新的 `layout-container`：

```html
<div class="layout-container hidden" id="layout-custom">
  <!-- 你的布局 HTML -->
</div>
```

2. 在 `LayoutEngine.layoutTitles` 中添加：

```javascript
layoutTitles: {
  // ... 现有布局
  'custom': 'Layout K — 自定义布局'
}
```

3. 在 `<select id="layoutSelect">` 中添加选项：

```html
<option value="custom">K. 自定义布局</option>
```

### 添加新风格

在 `LayoutEngine.stylePresets` 中添加：

```javascript
stylePresets: {
  // ... 现有风格
  'my-style': {
    accent: '#ff0000',        // 强调色
    bg: '#000000',            // 背景色
    textZh: '#ffffff',        // 文本色
    gradients: ['#color1', '#color2']  // 渐变色
  }
}
```

### 添加新 Mix 元素

1. 添加 CSS 类：

```css
.mix-my-effect {
  /* 你的效果样式 */
}
```

2. 在 `LayoutEngine.mixClasses` 中注册：

```javascript
mixClasses: {
  // ... 现有元素
  'my-effect': 'mix-my-effect'
}
```

3. 在 HTML 中添加切换按钮：

```html
<button class="mix-toggle" data-mix="my-effect">我的效果</button>
```

---

## 浏览器兼容性

| 浏览器 | 最低版本 | 支持情况 |
|--------|----------|----------|
| Chrome | 80+ | ✅ 完全支持 |
| Firefox | 75+ | ✅ 完全支持 |
| Safari | 13+ | ✅ 完全支持 |
| Edge | 80+ | ✅ 完全支持 |
| IE | 所有版本 | ❌ 不支持 |

### 使用的现代 CSS 特性

- CSS Grid (`grid-template-columns`, `grid-row`, etc.)
- CSS Custom Properties (`--variable`)
- `backdrop-filter: blur()`
- `clip-path` (多边形裁剪)
- `aspect-ratio`
- CSS Flexbox

---

## 更新日志

### v2.0.0 (2026-04-26)

#### 新增功能

- **自动排版引擎**: 完整的 JavaScript 配置系统
- **7 个新布局主题**:
  - 电影胶片风格
  - 对角线分割
  - 中心焦点
  - 瀑布流
  - 时间线
  - 分屏多画面
  - 马赛克拼图
- **6 大导演风格预设**:
  - 经典电影感
  - 韦斯·安德森
  - 克里斯托弗·诺兰
  - 王家卫
  - 斯坦利·库布里克
  - 宫崎骏
- **8 种 Mix 融合元素**:
  - 电影颗粒
  - 暗角
  - 漏光
  - 边框（细/粗/双）
  - 文字渐变
  - 文字底框
- **5 种色调滤镜**:
  - 暖色调
  - 冷色调
  - 复古棕
  - 黑白 Noir
- **随机生成功能**: 一键随机组合所有选项
- **交互式控制面板**: 固定顶部，实时预览

#### 优化改进

- 完整的响应式设计
- CSS 变量主题系统
- 模块化代码结构
- 更丰富的渐变配色

### v1.0.0 (原始版本)

- 3 种基础布局：长图、九宫格、轮播
- 静态 HTML/CSS 实现
- 基础电影感设计

---

## 设计理念

### 叙事结构

所有布局都遵循经典的五幕叙事结构：

1. **建立** (Establishing) - 全景设定场景
2. **发展** (Development) - 中景推进情节
3. **高潮** (Climax) - 特写放大情绪
4. **转折** (Turn) - 细节深化主题
5. **收尾** (Resolution) - 全景呼应开头

### 视觉语言

- **黄金比例**: 主要布局遵循 1:1.618 比例
- **三分法则**: 文字和重点元素放置在交叉点
- **视觉层级**: 通过大小、明暗、位置建立层次
- **呼吸空间**: 适当留白增强阅读体验

---

## 许可证

MIT License - 可自由使用、修改、分发。

---

## 联系方式

如有问题或建议，欢迎提交 Issue 或 PR。

---

**享受电影感叙事创作！** 🎬✨
