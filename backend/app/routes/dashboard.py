from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.database import get_db_connection

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/dashboard', methods=['GET'])
@jwt_required()
def get_dashboard_data():
    try:
        current_user_email = get_jwt_identity()
        
        conn = get_db_connection()
        
        # Get recent announcements
        announcements = conn.execute(
            'SELECT * FROM announcements ORDER BY created_at DESC LIMIT 5'
        ).fetchall()
        
        # Get upcoming events
        events = conn.execute(
            'SELECT * FROM events WHERE event_date >= datetime("now") ORDER BY event_date ASC LIMIT 5'
        ).fetchall()
        
        # Get recent materials
        materials = conn.execute(
            'SELECT * FROM materials ORDER BY created_at DESC LIMIT 5'
        ).fetchall()
        
        conn.close()
        
        return jsonify({
            'success': True,
            'announcements': [dict(row) for row in announcements],
            'events': [dict(row) for row in events],
            'materials': [dict(row) for row in materials]
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': 'Server error'}), 500