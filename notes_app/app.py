from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import sqlite3
from datetime import datetime
import os

app = Flask(__name__, template_folder='templates')
CORS(app)

DATABASE = 'notes.db'

def get_db():
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row
    return db

def init_db():
    if not os.path.exists(DATABASE):
        db = get_db()
        db.execute('''CREATE TABLE notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT,
            tags TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )''')
        db.commit()
        db.close()
        print("数据库初始化完成")

@app.route('/api/notes', methods=['GET'])
def get_notes():
    try:
        db = get_db()
        notes = db.execute('SELECT * FROM notes ORDER BY created_at DESC').fetchall()
        db.close()
        
        result = []
        for note in notes:
            result.append({
                'id': note['id'],
                'title': note['title'],
                'content': note['content'],
                'tags': note['tags'],
                'created_at': note['created_at'],
                'updated_at': note['updated_at']
            })
        
        return jsonify({'success': True, 'notes': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/notes/<int:note_id>', methods=['GET'])
def get_note(note_id):
    try:
        db = get_db()
        note = db.execute('SELECT * FROM notes WHERE id = ?', (note_id,)).fetchone()
        db.close()
        
        if note:
            return jsonify({
                'success': True,
                'note': {
                    'id': note['id'],
                    'title': note['title'],
                    'content': note['content'],
                    'tags': note['tags'],
                    'created_at': note['created_at'],
                    'updated_at': note['updated_at']
                }
            })
        else:
            return jsonify({'success': False, 'error': '笔记不存在'}), 404
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/notes', methods=['POST'])
def create_note():
    try:
        data = request.get_json()
        
        if not data or 'title' not in data:
            return jsonify({'success': False, 'error': '标题不能为空'}), 400
        
        title = data['title']
        content = data.get('content', '')
        tags = data.get('tags', '')
        
        db = get_db()
        cursor = db.execute(
            'INSERT INTO notes (title, content, tags) VALUES (?, ?, ?)',
            (title, content, tags)
        )
        note_id = cursor.lastrowid
        db.commit()
        db.close()
        
        return jsonify({
            'success': True,
            'message': '笔记创建成功',
            'note_id': note_id
        }), 201
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/notes/<int:note_id>', methods=['PUT'])
def update_note(note_id):
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'success': False, 'error': '没有提供更新数据'}), 400
        
        db = get_db()
        note = db.execute('SELECT * FROM notes WHERE id = ?', (note_id,)).fetchone()
        
        if not note:
            db.close()
            return jsonify({'success': False, 'error': '笔记不存在'}), 404
        
        title = data.get('title', note['title'])
        content = data.get('content', note['content'])
        tags = data.get('tags', note['tags'])
        
        db.execute(
            'UPDATE notes SET title = ?, content = ?, tags = ?, updated_at = ? WHERE id = ?',
            (title, content, tags, datetime.now(), note_id)
        )
        db.commit()
        db.close()
        
        return jsonify({'success': True, 'message': '笔记更新成功'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/notes/<int:note_id>', methods=['DELETE'])
def delete_note(note_id):
    try:
        db = get_db()
        note = db.execute('SELECT * FROM notes WHERE id = ?', (note_id,)).fetchone()
        
        if not note:
            db.close()
            return jsonify({'success': False, 'error': '笔记不存在'}), 404
        
        db.execute('DELETE FROM notes WHERE id = ?', (note_id,))
        db.commit()
        db.close()
        
        return jsonify({'success': True, 'message': '笔记删除成功'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/search', methods=['GET'])
def search_notes():
    try:
        query = request.args.get('q', '')
        
        if not query:
            return jsonify({'success': False, 'error': '搜索关键词不能为空'}), 400
        
        db = get_db()
        notes = db.execute(
            'SELECT * FROM notes WHERE title LIKE ? OR content LIKE ? OR tags LIKE ? ORDER BY created_at DESC',
            (f'%{query}%', f'%{query}%', f'%{query}%')
        ).fetchall()
        db.close()
        
        result = []
        for note in notes:
            result.append({
                'id': note['id'],
                'title': note['title'],
                'content': note['content'],
                'tags': note['tags'],
                'created_at': note['created_at'],
                'updated_at': note['updated_at']
            })
        
        return jsonify({'success': True, 'notes': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'ok', 'message': '笔记服务运行正常'})

if __name__ == '__main__':
    init_db()
    print("笔记应用启动在 http://localhost:5000")
    app.run(debug=True, port=5000)
