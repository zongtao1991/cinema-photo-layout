import json
import sqlite3
from pathlib import Path
from typing import Optional, List, Dict, Any
from contextlib import contextmanager

from config import settings, LAYOUTS_DATA, STYLES_DATA, MIX_ELEMENTS_DATA, FILTERS_DATA


class DatabaseManager:
    def __init__(self, db_path: Optional[Path] = None):
        self.db_path = db_path or settings.DATA_DIR / "layout_engine.db"
        self._init_database()
    
    def _get_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    @contextmanager
    def get_cursor(self):
        conn = self._get_connection()
        try:
            cursor = conn.cursor()
            yield cursor
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    def _init_database(self):
        with self.get_cursor() as cursor:
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS layouts (
                    id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    description TEXT,
                    config TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS styles (
                    id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    description TEXT,
                    config TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS mix_elements (
                    id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    description TEXT,
                    config TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS filters (
                    id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    description TEXT,
                    config TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS user_projects (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    project_name TEXT,
                    layout_id TEXT,
                    style_id TEXT,
                    filter_id TEXT,
                    mix_elements TEXT,
                    photos TEXT,
                    texts TEXT,
                    config_override TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            self._seed_initial_data(cursor)
    
    def _seed_initial_data(self, cursor):
        cursor.execute('SELECT COUNT(*) FROM layouts')
        if cursor.fetchone()[0] == 0:
            for layout in LAYOUTS_DATA:
                cursor.execute(
                    'INSERT INTO layouts (id, name, description, config) VALUES (?, ?, ?, ?)',
                    (layout['id'], layout['name'], layout['description'], json.dumps(layout, ensure_ascii=False))
                )
        
        cursor.execute('SELECT COUNT(*) FROM styles')
        if cursor.fetchone()[0] == 0:
            for style in STYLES_DATA:
                cursor.execute(
                    'INSERT INTO styles (id, name, description, config) VALUES (?, ?, ?, ?)',
                    (style['id'], style['name'], style['description'], json.dumps(style, ensure_ascii=False))
                )
        
        cursor.execute('SELECT COUNT(*) FROM mix_elements')
        if cursor.fetchone()[0] == 0:
            for mix in MIX_ELEMENTS_DATA:
                cursor.execute(
                    'INSERT INTO mix_elements (id, name, description, config) VALUES (?, ?, ?, ?)',
                    (mix['id'], mix['name'], mix['description'], json.dumps(mix, ensure_ascii=False))
                )
        
        cursor.execute('SELECT COUNT(*) FROM filters')
        if cursor.fetchone()[0] == 0:
            for filter_data in FILTERS_DATA:
                cursor.execute(
                    'INSERT INTO filters (id, name, description, config) VALUES (?, ?, ?, ?)',
                    (filter_data['id'], filter_data['name'], filter_data['description'], json.dumps(filter_data, ensure_ascii=False))
                )
    
    def get_layout(self, layout_id: str) -> Optional[Dict[str, Any]]:
        with self.get_cursor() as cursor:
            cursor.execute('SELECT * FROM layouts WHERE id = ?', (layout_id,))
            row = cursor.fetchone()
            if row:
                return json.loads(row['config'])
            return None
    
    def get_all_layouts(self) -> List[Dict[str, Any]]:
        with self.get_cursor() as cursor:
            cursor.execute('SELECT * FROM layouts')
            rows = cursor.fetchall()
            return [json.loads(row['config']) for row in rows]
    
    def get_style(self, style_id: str) -> Optional[Dict[str, Any]]:
        with self.get_cursor() as cursor:
            cursor.execute('SELECT * FROM styles WHERE id = ?', (style_id,))
            row = cursor.fetchone()
            if row:
                return json.loads(row['config'])
            return None
    
    def get_all_styles(self) -> List[Dict[str, Any]]:
        with self.get_cursor() as cursor:
            cursor.execute('SELECT * FROM styles')
            rows = cursor.fetchall()
            return [json.loads(row['config']) for row in rows]
    
    def get_mix_element(self, mix_id: str) -> Optional[Dict[str, Any]]:
        with self.get_cursor() as cursor:
            cursor.execute('SELECT * FROM mix_elements WHERE id = ?', (mix_id,))
            row = cursor.fetchone()
            if row:
                return json.loads(row['config'])
            return None
    
    def get_all_mix_elements(self) -> List[Dict[str, Any]]:
        with self.get_cursor() as cursor:
            cursor.execute('SELECT * FROM mix_elements')
            rows = cursor.fetchall()
            return [json.loads(row['config']) for row in rows]
    
    def get_filter(self, filter_id: str) -> Optional[Dict[str, Any]]:
        with self.get_cursor() as cursor:
            cursor.execute('SELECT * FROM filters WHERE id = ?', (filter_id,))
            row = cursor.fetchone()
            if row:
                return json.loads(row['config'])
            return None
    
    def get_all_filters(self) -> List[Dict[str, Any]]:
        with self.get_cursor() as cursor:
            cursor.execute('SELECT * FROM filters')
            rows = cursor.fetchall()
            return [json.loads(row['config']) for row in rows]
    
    def save_project(self, project_data: Dict[str, Any]) -> int:
        with self.get_cursor() as cursor:
            cursor.execute('''
                INSERT INTO user_projects 
                (project_name, layout_id, style_id, filter_id, mix_elements, photos, texts, config_override)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                project_data.get('project_name', 'Untitled Project'),
                project_data.get('layout_id'),
                project_data.get('style_id'),
                project_data.get('filter_id'),
                json.dumps(project_data.get('mix_elements', []), ensure_ascii=False),
                json.dumps(project_data.get('photos', []), ensure_ascii=False),
                json.dumps(project_data.get('texts', []), ensure_ascii=False),
                json.dumps(project_data.get('config_override', {}), ensure_ascii=False)
            ))
            return cursor.lastrowid
    
    def get_project(self, project_id: int) -> Optional[Dict[str, Any]]:
        with self.get_cursor() as cursor:
            cursor.execute('SELECT * FROM user_projects WHERE id = ?', (project_id,))
            row = cursor.fetchone()
            if row:
                return {
                    'id': row['id'],
                    'project_name': row['project_name'],
                    'layout_id': row['layout_id'],
                    'style_id': row['style_id'],
                    'filter_id': row['filter_id'],
                    'mix_elements': json.loads(row['mix_elements']) if row['mix_elements'] else [],
                    'photos': json.loads(row['photos']) if row['photos'] else [],
                    'texts': json.loads(row['texts']) if row['texts'] else [],
                    'config_override': json.loads(row['config_override']) if row['config_override'] else {},
                    'created_at': row['created_at'],
                    'updated_at': row['updated_at']
                }
            return None


db = DatabaseManager()
