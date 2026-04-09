"""
Flask Backend Example for AI Edge Agent System
This file shows how to structure your Flask backend to work with the React frontend.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import hashlib
import jsonify
from datetime import datetime
import random

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication

# ==================== Database Setup ====================

def init_db():
    """Initialize SQLite database"""
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

# ==================== Authentication Endpoints ====================

@app.route('/signup', methods=['POST'])
def signup():
    """User sign up endpoint"""
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        # Validation
        if not username or not password:
            return jsonify({'message': 'Username and password required'}), 400
        
        if len(password) < 6:
            return jsonify({'message': 'Password must be at least 6 characters'}), 400
        
        # Hash password
        hashed_password = hash_password(password)
        
        # Store in database
        conn = sqlite3.connect('users.db')
        c = conn.cursor()
        try:
            c.execute(
                'INSERT INTO users (username, password) VALUES (?, ?)',
                (username, hashed_password)
            )
            conn.commit()
            conn.close()
            return jsonify({'message': 'User created successfully'}), 201
        except sqlite3.IntegrityError:
            conn.close()
            return jsonify({'message': 'Username already exists'}), 400
        
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

@app.route('/login', methods=['POST'])
def login():
    """User login endpoint"""
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        # Validation
        if not username or not password:
            return jsonify({'message': 'Username and password required'}), 400
        
        # Verify credentials
        hashed_password = hash_password(password)
        conn = sqlite3.connect('users.db')
        c = conn.cursor()
        c.execute('SELECT * FROM users WHERE username = ? AND password = ?',
                  (username, hashed_password))
        user = c.fetchone()
        conn.close()
        
        if user:
            return jsonify({'message': 'Login successful', 'username': username}), 200
        else:
            return jsonify({'message': 'Invalid credentials'}), 401
    
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

# ==================== Task Processing Endpoints ====================

@app.route('/process', methods=['POST'])
def process_task():
    """Process task - decide EDGE or CLOUD"""
    try:
        data = request.get_json()
        task_size = data.get('task_size', 50)
        
        # Mock decision logic: EDGE for small tasks, CLOUD for large
        decision = 'EDGE' if task_size < 60 else 'CLOUD'
        execution_time = random.randint(100, 1000)
        
        return jsonify({
            'decision': decision,
            'result': f'Task completed on {decision}',
            'execution_time': execution_time,
            'task_size': task_size
        }), 200
    
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

@app.route('/status', methods=['GET'])
def get_status():
    """Get device status (CPU, Memory, etc.)"""
    try:
        # Mock status data - replace with actual system monitoring
        cpu_usage = random.randint(20, 80)
        memory_usage = random.randint(30, 90)
        status = 'healthy' if (cpu_usage < 80 and memory_usage < 80) else 'warning'
        
        return jsonify({
            'cpu_usage': cpu_usage,
            'memory_usage': memory_usage,
            'status': status,
            'timestamp': datetime.now().isoformat()
        }), 200
    
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

@app.route('/update', methods=['POST'])
def update_model():
    """Update AI model"""
    try:
        # TODO: Implement actual model update logic
        return jsonify({
            'message': 'Model updated successfully',
            'version': '1.0.1',
            'timestamp': datetime.now().isoformat()
        }), 200
    
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

# ==================== Health Check ====================

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'}), 200

# ==================== Main ====================

if __name__ == '__main__':
    init_db()  # Initialize database
    app.run(debug=True, host='0.0.0.0', port=5000)
