from flask import Blueprint, jsonify, send_file
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.database import get_db_connection
import os

materials_bp = Blueprint('materials', __name__)

@materials_bp.route('/materials', methods=['GET'])
@jwt_required()
def get_materials():
    try:
        conn = get_db_connection()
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

@materials_bp.route('/courses', methods=['GET'])
@jwt_required()
def get_courses():
    try:
        conn = get_db_connection()
        courses = conn.execute(
            'SELECT DISTINCT course FROM materials ORDER BY course'
        ).fetchall()
        conn.close()
        
        return jsonify({
            'success': True,
            'courses': [row['course'] for row in courses]
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': 'Server error'}), 500

@materials_bp.route('/download/<int:material_id>', methods=['GET'])
@jwt_required()
def download_material(material_id):
    try:
        conn = get_db_connection()
        material = conn.execute(
            'SELECT * FROM materials WHERE id = ?', (material_id,)
        ).fetchone()
        conn.close()
        
        if not material:
            return jsonify({'success': False, 'message': 'Material not found'}), 404
        
        file_path = material['file_path']
        if os.path.exists(file_path):
            return send_file(file_path, as_attachment=True, download_name=material['filename'])
        else:
            return jsonify({'success': False, 'message': 'File not found'}), 404
            
    except Exception as e:
        return jsonify({'success': False, 'message': 'Server error'}), 500