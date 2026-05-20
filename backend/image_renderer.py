import os
import math
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from dataclasses import dataclass

from config import settings


@dataclass
class RenderConfig:
    width: int = 1242
    style: Dict[str, Any] = None
    mix_elements: List[str] = None
    filter_config: Dict[str, Any] = None
    quality: int = 95


class ImageRenderer:
    def __init__(self):
        self.font_paths = self._get_font_paths()
        self.default_font_size = {
            'title': 72,
            'subtitle': 48,
            'body': 36,
            'small': 24,
            'mono': 20
        }
    
    def _get_font_paths(self) -> Dict[str, str]:
        system_fonts = {
            'windows': {
                'zh': 'C:/Windows/Fonts/msyh.ttc',
                'en': 'C:/Windows/Fonts/arial.ttf',
                'mono': 'C:/Windows/Fonts/consola.ttf'
            },
            'mac': {
                'zh': '/Library/Fonts/Songti.ttc',
                'en': '/Library/Fonts/Arial.ttf',
                'mono': '/Library/Fonts/Courier New.ttf'
            },
            'linux': {
                'zh': '/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf',
                'en': '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
                'mono': '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
            }
        }
        
        import platform
        system = platform.system().lower()
        if 'windows' in system:
            return system_fonts['windows']
        elif 'darwin' in system:
            return system_fonts['mac']
        else:
            return system_fonts['linux']
    
    def _get_font(self, font_type: str = 'zh', size: int = 36) -> ImageFont.FreeTypeFont:
        try:
            font_path = self.font_paths.get(font_type, self.font_paths.get('en'))
            if font_path and os.path.exists(font_path):
                return ImageFont.truetype(font_path, size)
        except Exception:
            pass
        return ImageFont.load_default()
    
    def _hex_to_rgb(self, hex_color: str) -> Tuple[int, int, int]:
        hex_color = hex_color.lstrip('#')
        if len(hex_color) == 3:
            hex_color = ''.join(c * 2 for c in hex_color)
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    
    def _apply_filter(self, image: Image.Image, filter_config: Dict[str, Any]) -> Image.Image:
        if not filter_config or filter_config.get('filter_type') == 'none':
            return image
        
        params = filter_config.get('params', {})
        filter_type = filter_config.get('filter_type')
        
        if filter_type == 'sepia':
            sepia_intensity = params.get('sepia', 0.4)
            sepia_kernel = [
                0.393 + 0.607 * (1 - sepia_intensity),
                0.769 - 0.769 * (1 - sepia_intensity),
                0.189 - 0.189 * (1 - sepia_intensity),
                0,
                0.349 - 0.349 * (1 - sepia_intensity),
                0.686 + 0.314 * (1 - sepia_intensity),
                0.168 - 0.168 * (1 - sepia_intensity),
                0,
                0.272 - 0.272 * (1 - sepia_intensity),
                0.534 - 0.534 * (1 - sepia_intensity),
                0.131 + 0.869 * (1 - sepia_intensity),
                0,
            ]
            image = image.convert('RGB')
            image = image.filter(ImageFilter.Color3DLUT(2, sepia_kernel))
        
        elif filter_type == 'noir':
            image = image.convert('L').convert('RGB')
            contrast = params.get('contrast', 1.2)
            enhancer = ImageEnhance.Contrast(image)
            image = enhancer.enhance(contrast)
        
        elif filter_type == 'warm':
            image = image.convert('RGB')
            r, g, b = image.split()
            r = r.point(lambda i: min(255, int(i * 1.1)))
            b = b.point(lambda i: max(0, int(i * 0.9)))
            image = Image.merge('RGB', (r, g, b))
        
        elif filter_type == 'cool':
            image = image.convert('RGB')
            r, g, b = image.split()
            r = r.point(lambda i: max(0, int(i * 0.9)))
            b = b.point(lambda i: min(255, int(i * 1.1)))
            image = Image.merge('RGB', (r, g, b))
        
        contrast = params.get('contrast')
        if contrast:
            enhancer = ImageEnhance.Contrast(image)
            image = enhancer.enhance(contrast)
        
        saturation = params.get('saturation')
        if saturation:
            enhancer = ImageEnhance.Color(image)
            image = enhancer.enhance(saturation)
        
        return image
    
    def _apply_mix_elements(self, image: Image.Image, mix_elements: List[str], style: Dict[str, Any]) -> Image.Image:
        if not mix_elements:
            return image
        
        draw = ImageDraw.Draw(image)
        width, height = image.size
        
        accent_color = self._hex_to_rgb(style.get('accent_color', '#c4a882'))
        
        for mix in mix_elements:
            if mix == 'grain':
                import numpy as np
                arr = np.array(image)
                noise = np.random.normal(0, 15, arr.shape).astype(np.int16)
                arr = np.clip(arr + noise, 0, 255).astype(np.uint8)
                image = Image.fromarray(arr)
                draw = ImageDraw.Draw(image)
            
            elif mix == 'vignette':
                vignette = Image.new('L', (width, height), 0)
                v_draw = ImageDraw.Draw(vignette)
                v_draw.ellipse([(0, 0), (width, height)], fill=255)
                vignette = vignette.filter(ImageFilter.GaussianBlur(radius=width // 10))
                arr = np.array(image)
                v_arr = np.array(vignette) / 255.0
                v_arr = 0.3 + 0.7 * v_arr
                arr = (arr * v_arr[:, :, np.newaxis]).astype(np.uint8)
                image = Image.fromarray(arr)
                draw = ImageDraw.Draw(image)
            
            elif mix == 'light-leak':
                leak = Image.new('RGBA', (width, height), (0, 0, 0, 0))
                l_draw = ImageDraw.Draw(leak)
                l_draw.ellipse([(-width//2, -height//2), (width//2, height//2)], fill=(255, 100, 50, 30))
                l_draw.ellipse([(width//2, height//2), (width*3//2, height*3//2)], fill=(100, 200, 255, 20))
                image = image.convert('RGBA')
                image = Image.alpha_composite(image, leak)
                image = image.convert('RGB')
                draw = ImageDraw.Draw(image)
            
            elif mix == 'border':
                border_width = 4
                draw.rectangle([(border_width, border_width), (width - border_width, height - border_width)], outline=accent_color, width=border_width)
            
            elif mix == 'border-thick':
                border_width = 8
                draw.rectangle([(border_width, border_width), (width - border_width, height - border_width)], outline=accent_color, width=border_width)
            
            elif mix == 'border-double':
                outer_width = 2
                inner_width = 2
                gap = 4
                draw.rectangle([(outer_width, outer_width), (width - outer_width, height - outer_width)], outline=accent_color, width=outer_width)
                draw.rectangle([(outer_width + inner_width + gap, outer_width + inner_width + gap), 
                               (width - outer_width - inner_width - gap, height - outer_width - inner_width - gap)], 
                               outline=accent_color, width=inner_width)
        
        return image
    
    def _draw_text(self, draw: ImageDraw.ImageDraw, text: str, position: Tuple[int, int], 
                  font_type: str = 'zh', size: int = 36, color: Tuple[int, int, int] = (232, 228, 223),
                  max_width: int = None, line_spacing: int = 10) -> int:
        font = self._get_font(font_type, size)
        
        if max_width:
            lines = []
            current_line = ''
            words = text.replace('\n', ' \n ').split()
            
            for word in words:
                if word == '\n':
                    lines.append(current_line.strip())
                    current_line = ''
                    continue
                test_line = current_line + (' ' if current_line else '') + word
                bbox = draw.textbbox((0, 0), test_line, font=font)
                if bbox[2] <= max_width:
                    current_line = test_line
                else:
                    if current_line:
                        lines.append(current_line)
                    current_line = word
            if current_line:
                lines.append(current_line)
        else:
            lines = text.split('\n')
        
        y_offset = 0
        for line in lines:
            if line:
                draw.text((position[0], position[1] + y_offset), line, font=font, fill=color)
                bbox = draw.textbbox((0, 0), line, font=font)
                y_offset += bbox[3] + line_spacing
        
        return y_offset
    
    def _create_gradient_background(self, width: int, height: int, 
                                     colors: List[str], direction: str = 'vertical') -> Image.Image:
        image = Image.new('RGB', (width, height))
        draw = ImageDraw.Draw(image)
        
        if len(colors) == 1:
            color = self._hex_to_rgb(colors[0])
            draw.rectangle([(0, 0), (width, height)], fill=color)
            return image
        
        rgb_colors = [self._hex_to_rgb(c) for c in colors]
        
        if direction == 'vertical':
            for y in range(height):
                ratio = y / height
                color_idx = int(ratio * (len(rgb_colors) - 1))
                if color_idx >= len(rgb_colors) - 1:
                    color = rgb_colors[-1]
                else:
                    local_ratio = (ratio * (len(rgb_colors) - 1)) - color_idx
                    c1 = rgb_colors[color_idx]
                    c2 = rgb_colors[color_idx + 1]
                    color = tuple(int(c1[i] + (c2[i] - c1[i]) * local_ratio) for i in range(3))
                draw.line([(0, y), (width, y)], fill=color)
        else:
            for x in range(width):
                ratio = x / width
                color_idx = int(ratio * (len(rgb_colors) - 1))
                if color_idx >= len(rgb_colors) - 1:
                    color = rgb_colors[-1]
                else:
                    local_ratio = (ratio * (len(rgb_colors) - 1)) - color_idx
                    c1 = rgb_colors[color_idx]
                    c2 = rgb_colors[color_idx + 1]
                    color = tuple(int(c1[i] + (c2[i] - c1[i]) * local_ratio) for i in range(3))
                draw.line([(x, 0), (x, height)], fill=color)
        
        return image
    
    def render_long_layout(self, photos: List[str], texts: List[Dict[str, str]], 
                           config: RenderConfig) -> Image.Image:
        style = config.style or {}
        gradient_colors = style.get('gradient_colors', ['#2a3540', '#1a2028', '#0f1318'])
        text_color = self._hex_to_rgb(style.get('text_color', '#e8e4df'))
        bg_color = self._hex_to_rgb(style.get('bg_color', '#0a0a0a'))
        
        section_heights = [900, 700, 700, 1000, 1100]
        total_height = sum(section_heights)
        
        final_image = Image.new('RGB', (config.width, total_height), bg_color)
        
        y_offset = 0
        
        for i, (section_height, photo_path, text_item) in enumerate(zip(section_heights, photos + [None] * 5, texts + [{'zh': '', 'en': ''}] * 5)):
            section_image = Image.new('RGB', (config.width, section_height), bg_color)
            draw = ImageDraw.Draw(section_image)
            
            if photo_path and os.path.exists(photo_path):
                try:
                    photo = Image.open(photo_path).convert('RGB')
                    photo = self._resize_and_crop(photo, config.width, section_height)
                    section_image.paste(photo, (0, 0))
                except Exception:
                    section_image = self._create_gradient_background(config.width, section_height, gradient_colors)
                    draw = ImageDraw.Draw(section_image)
            else:
                section_image = self._create_gradient_background(config.width, section_height, gradient_colors)
                draw = ImageDraw.Draw(section_image)
            
            if i == 0:
                overlay = Image.new('RGBA', (config.width, section_height), (0, 0, 0, 0))
                o_draw = ImageDraw.Draw(overlay)
                for y in range(section_height // 2, section_height):
                    alpha = int(255 * (y - section_height // 2) / (section_height // 2))
                    o_draw.line([(0, y), (config.width, y)], fill=(0, 0, 0, alpha))
                section_image = section_image.convert('RGBA')
                section_image = Image.alpha_composite(section_image, overlay)
                section_image = section_image.convert('RGB')
                draw = ImageDraw.Draw(section_image)
                
                if text_item.get('zh'):
                    text_y = section_height - 160
                    self._draw_text(draw, text_item['zh'], (80, text_y), 
                                   size=72, color=text_color, max_width=config.width - 160)
                if text_item.get('en'):
                    en_y = section_height - 80
                    self._draw_text(draw, text_item['en'], (80, en_y), 
                                   font_type='en', size=36, color=(200, 195, 188), max_width=config.width - 160)
            
            elif i in [1, 2]:
                is_left_photo = (i == 1)
                col_width = config.width // 2
                
                if is_left_photo:
                    text_x = col_width + 60
                    photo_x = 0
                else:
                    text_x = 60
                    photo_x = col_width
                
                if photo_path and os.path.exists(photo_path):
                    try:
                        photo = Image.open(photo_path).convert('RGB')
                        photo = self._resize_and_crop(photo, col_width, section_height)
                        section_image.paste(photo, (photo_x, 0))
                    except Exception:
                        pass
                
                if text_item.get('zh'):
                    self._draw_text(draw, text_item['zh'], (text_x, section_height // 2 - 80), 
                                   size=48, color=text_color, max_width=col_width - 120)
                if text_item.get('en'):
                    self._draw_text(draw, text_item['en'], (text_x, section_height // 2 + 40), 
                                   font_type='en', size=30, color=(200, 195, 188), max_width=col_width - 120)
            
            elif i == 3:
                overlay = Image.new('RGBA', (config.width, section_height), (0, 0, 0, 0))
                o_draw = ImageDraw.Draw(overlay)
                for y in range(section_height):
                    if y < section_height * 0.3:
                        alpha = int(76 * (1 - y / (section_height * 0.3)))
                    elif y > section_height * 0.6:
                        alpha = int(217 * (y - section_height * 0.6) / (section_height * 0.4))
                    else:
                        alpha = 0
                    o_draw.line([(0, y), (config.width, y)], fill=(0, 0, 0, alpha))
                section_image = section_image.convert('RGBA')
                section_image = Image.alpha_composite(section_image, overlay)
                section_image = section_image.convert('RGB')
                draw = ImageDraw.Draw(section_image)
                
                if text_item.get('zh'):
                    text_y = section_height - 180
                    self._draw_text(draw, text_item['zh'], (80, text_y), 
                                   size=56, color=text_color, max_width=config.width - 160)
                if text_item.get('en'):
                    en_y = section_height - 100
                    self._draw_text(draw, text_item['en'], (80, en_y), 
                                   font_type='en', size=32, color=(200, 195, 188), max_width=config.width - 160)
            
            elif i == 4:
                center_y = section_height // 2
                if text_item.get('zh'):
                    bbox = draw.textbbox((0, 0), text_item['zh'], font=self._get_font('zh', 52))
                    text_width = bbox[2]
                    self._draw_text(draw, text_item['zh'], 
                                   ((config.width - text_width) // 2, center_y - 60), 
                                   size=52, color=text_color, max_width=config.width - 160)
                if text_item.get('en'):
                    bbox = draw.textbbox((0, 0), text_item['en'], font=self._get_font('en', 32))
                    text_width = bbox[2]
                    self._draw_text(draw, text_item['en'], 
                                   ((config.width - text_width) // 2, center_y + 20), 
                                   font_type='en', size=32, color=(200, 195, 188), max_width=config.width - 160)
            
            final_image.paste(section_image, (0, y_offset))
            y_offset += section_height
        
        return final_image
    
    def _resize_and_crop(self, image: Image.Image, target_width: int, target_height: int) -> Image.Image:
        src_ratio = image.width / image.height
        target_ratio = target_width / target_height
        
        if src_ratio > target_ratio:
            new_height = target_height
            new_width = int(new_height * src_ratio)
        else:
            new_width = target_width
            new_height = int(new_width / src_ratio)
        
        image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        left = (new_width - target_width) // 2
        top = (new_height - target_height) // 2
        right = left + target_width
        bottom = top + target_height
        
        return image.crop((left, top, right, bottom))
    
    def render(self, layout_type: str, photos: List[str], texts: List[Dict[str, str]],
               config: RenderConfig) -> Path:
        if layout_type == 'long':
            image = self.render_long_layout(photos, texts, config)
        else:
            image = self.render_long_layout(photos, texts, config)
        
        if config.filter_config:
            image = self._apply_filter(image, config.filter_config)
        
        if config.mix_elements:
            image = self._apply_mix_elements(image, config.mix_elements, config.style or {})
        
        import uuid
        output_path = settings.OUTPUT_DIR / f"{uuid.uuid4()}.jpg"
        image.save(output_path, 'JPEG', quality=config.quality, optimize=True)
        
        return output_path


renderer = ImageRenderer()
