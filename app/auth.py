from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity, get_jwt
from app.models import User
from app.utils import validate_request

auth_bp = Blueprint('auth', __name__)

blacklist = set()

@auth_bp.route('/register', methods=['POST'])
@validate_request(['email', 'password'])
def register():
    """
    Register a new user
    ---
    tags:
      - Authentication
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - email
            - password
          properties:
            email:
              type: string
              example: user@example.com
            password:
              type: string
              example: password123
    responses:
      201:
        description: User created successfully
        schema:
          type: object
          properties:
            message:
              type: string
            user:
              type: object
              properties:
                id:
                  type: integer
                email:
                  type: string
      400:
        description: Validation error
      409:
        description: Email already registered
      500:
        description: Registration failed
    """
    data = request.get_json()
    email = data['email']
    password = data['password']
    
    if len(password) < 6:
        return jsonify({'error': 'Password must be at least 6 characters'}), 400
    
    existing_user = User.find_by_email(email)
    if existing_user:
        return jsonify({'error': 'Email already registered'}), 409
    
    try:
        user = User.create(email, password)
        return jsonify({
            'message': 'User created successfully',
            'user': {'id': user['id'], 'email': user['email']}
        }), 201
    except Exception as e:
        return jsonify({'error': 'Registration failed'}), 500

@auth_bp.route('/login', methods=['POST'])
@validate_request(['email', 'password'])
def login():
    """
    Login user
    ---
    tags:
      - Authentication
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - email
            - password
          properties:
            email:
              type: string
              example: user@example.com
            password:
              type: string
              example: password123
    responses:
      200:
        description: Login successful
        schema:
          type: object
          properties:
            access_token:
              type: string
            user:
              type: object
              properties:
                id:
                  type: integer
                email:
                  type: string
      401:
        description: Invalid credentials
    """
    data = request.get_json()
    email = data['email']
    password = data['password']
    
    user = User.find_by_email(email)
    
    if not user or not User.verify_password(user['password_hash'], password):
        return jsonify({'error': 'Invalid credentials'}), 401
    
    access_token = create_access_token(identity=str(user['id']))
    
    return jsonify({
        'access_token': access_token,
        'user': {'id': user['id'], 'email': user['email']}
    }), 200

@auth_bp.route('/logout', methods=['POST'])
@jwt_required()
def logout():
    """
    Logout user
    ---
    tags:
      - Authentication
    security:
      - Bearer: []
    responses:
      200:
        description: Successfully logged out
      401:
        description: Unauthorized
    """
    jti = get_jwt()['jti']
    blacklist.add(jti)
    return jsonify({'message': 'Successfully logged out'}), 200

@auth_bp.route('/me', methods=['GET'])
@jwt_required()
def get_current_user():
    """
    Get current user
    ---
    tags:
      - Authentication
    security:
      - Bearer: []
    responses:
      200:
        description: Current user ID
        schema:
          type: object
          properties:
            user_id:
              type: integer
      401:
        description: Unauthorized
    """
    user_id = int(get_jwt_identity())
    return jsonify({'user_id': user_id}), 200
