from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from werkzeug.utils import secure_filename
from app.models.database import get_db_connection
import os
import uuid

admin_bp = Blueprint('admin', __name__)

def allowed_file(filename):
    ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif', 'doc', 'docx', 'ppt', 'pptx', 'zip'}
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@admin_bp.route('/materials', methods=['GET'])
@jwt_required()
def get_admin_materials():
    try:
        current_user_email = get_jwt_identity()
        
        # Check if user is admin
        conn = get_db_connection()
        user = conn.execute('SELECT role FROM users WHERE email = ?', (current_user_email,)).fetchone()
        
        if not user or user['role'] != 'admin':
            return jsonify({'success': False, 'message': 'Unauthorized'}), 403
        
        materials = conn.execute(
            'SELECT * FROM materials ORDER BY created_at DESC'
        ).fetchall()
        conn.close()
        
        return jsonify({
            'success': True,
            'materials': [dict(row) for row in materials]
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': 'Server error'}), 500

@admin_bp.route('/materials', methods=['POST'])
@jwt_required()
def upload_material():
    try:
        current_user_email = get_jwt_identity()
        
        # Check if user is admin
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE email = ?', (current_user_email,)).fetchone()
        
        if not user or user['role'] != 'admin':
            return jsonify({'success': False, 'message': 'Unauthorized'}), 403
        
        # Check if file is in request
        if 'file' not in request.files:
            return jsonify({'success': False, 'message': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'success': False, 'message': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'success': False, 'message': 'File type not allowed'}), 400
        
        # Get form data
        title = request.form.get('title')
        description = request.form.get('description')
        course = request.form.get('course')
        type_val = request.form.get('type')
        
        if not all([title, description, course, type_val]):
            return jsonify({'success': False, 'message': 'All fields are required'}), 400
        
        # Save file
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4()}_{filename}"
        file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], unique_filename)
        
        # Create upload directory if it doesn't exist
        os.makedirs(current_app.config['UPLOAD_FOLDER'], exist_ok=True)
        
        file.save(file_path)
        
        # Save to database
        conn.execute('''
            INSERT INTO materials (title, description, course, type, filename, file_path, uploaded_by)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (title, description, course, type_val, filename, file_path, user['name']))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Material uploaded successfully'})
        
    except Exception as e:
        return jsonify({'success': False, 'message': 'Server error'}), 500

@admin_bp.route('/announcements', methods=['GET'])
@jwt_required()
def get_admin_announcements():
    try:
        current_user_email = get_jwt_identity()
        
        # Check if user is admin
        conn = get_db_connection()
        user = conn.execute('SELECT role FROM users WHERE email = ?', (current_user_email,)).fetchone()
        
        if not user or user['role'] != 'admin':
            return jsonify({'success': False, 'message': 'Unauthorized'}), 403
        
        announcements = conn.execute(
            'SELECT * FROM announcements ORDER BY created_at DESC'
        ).fetchall()
        conn.close()
        
        return jsonify({
            'success': True,
            'announcements': [dict(row) for row in announcements]
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': 'Server error'}), 500

@admin_bp.route('/announcements', methods=['POST'])
@jwt_required()
def create_announcement():
    try:
        current_user_email = get_jwt_identity()
        
        # Check if user is admin
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE email = ?', (current_user_email,)).fetchone()
        
        if not user or user['role'] != 'admin':
            return jsonify({'success': False, 'message': 'Unauthorized'}), 403
        
        data = request.get_json()
        title = data.get('title')
        content = data.get('content')
        
        if not title or not content:
            return jsonify({'success': False, 'message': 'Title and content are required'}), 400
        
        conn.execute('''
            INSERT INTO announcements (title, content, created_by)
            VALUES (?, ?, ?)
        ''', (title, content, user['name']))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Announcement created successfully'})
        
    except Exception as e:
        return jsonify({'success': False, 'message': 'Server error'}), 500

@admin_bp.route('/events', methods=['GET'])
@jwt_required()
def get_admin_events():
    try:
        current_user_email = get_jwt_identity()
        
        # Check if user is admin
        conn = get_db_connection()
        user = conn.execute('SELECT role FROM users WHERE email = ?', (current_user_email,)).fetchone()
        
        if not user or user['role'] != 'admin':
            return jsonify({'success': False, 'message': 'Unauthorized'}), 403
        
        events = conn.execute(
            'SELECT * FROM events ORDER BY event_date ASC'
        ).fetchall()
        conn.close()
        
        return jsonify({
            'success': True,
            'events': [dict(row) for row in events]
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': 'Server error'}), 500

@admin_bp.route('/events', methods=['POST'])
@jwt_required()
def create_event():
    try:
        current_user_email = get_jwt_identity()
        
        # Check if user is admin
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE email = ?', (current_user_email,)).fetchone()
        
        if not user or user['role'] != 'admin':
            return jsonify({'success': False, 'message': 'Unauthorized'}), 403
        
        data = request.get_json()
        title = data.get('title')
        description = data.get('description')
        event_date = data.get('event_date')
        
        if not title or not event_date:
            return jsonify({'success': False, 'message': 'Title and event date are required'}), 400
        
        conn.execute('''
            INSERT INTO events (title, description, event_date, created_by)
            VALUES (?, ?, ?, ?)
        ''', (title, description, event_date, user['name']))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Event created successfully'})
        
    except Exception as e:
        return jsonify({'success': False, 'message': 'Server error'}), 500