from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import Task
from app.utils import validate_request

tasks_bp = Blueprint('tasks', __name__)

@tasks_bp.route('', methods=['GET'])
@jwt_required()
def get_tasks():
    """
    Get all tasks for authenticated user
    ---
    tags:
      - Tasks
    security:
      - Bearer: []
    parameters:
      - in: query
        name: status
        type: string
        enum: [todo, inprogress, done]
        description: Filter by status
      - in: query
        name: priority
        type: string
        enum: [low, medium, high]
        description: Filter by priority
    responses:
      200:
        description: List of tasks
        schema:
          type: object
          properties:
            tasks:
              type: array
              items:
                type: object
      401:
        description: Unauthorized
      500:
        description: Server error
    """
    user_id = int(get_jwt_identity())
    status = request.args.get('status')
    priority = request.args.get('priority')
    
    try:
        tasks = Task.get_all_by_user(user_id, status, priority)
        return jsonify({'tasks': tasks}), 200
    except Exception as e:
        return jsonify({'error': 'Failed to fetch tasks'}), 500

@tasks_bp.route('', methods=['POST'])
@jwt_required()
@validate_request(['title'])
def create_task():
    """
    Create a new task
    ---
    tags:
      - Tasks
    security:
      - Bearer: []
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - title
          properties:
            title:
              type: string
              example: Complete project
            description:
              type: string
              example: Finish the assessment
            due_date:
              type: string
              format: date
              example: 2026-04-10
            priority:
              type: string
              enum: [low, medium, high]
              example: high
            status:
              type: string
              enum: [todo, inprogress, done]
              example: todo
    responses:
      201:
        description: Task created successfully
      400:
        description: Validation error
      401:
        description: Unauthorized
      500:
        description: Server error
    """
    user_id = int(get_jwt_identity())
    data = request.get_json()
    
    title = data['title']
    description = data.get('description', '')
    due_date = data.get('due_date')
    priority = data.get('priority', 'low')
    status = data.get('status', 'todo')
    
    if priority not in ['low', 'medium', 'high']:
        return jsonify({'error': 'Priority must be low, medium, or high'}), 400
    
    if status not in ['todo', 'inprogress', 'done']:
        return jsonify({'error': 'Status must be todo, inprogress, or done'}), 400
    
    try:
        task = Task.create(user_id, title, description, due_date, priority, status)
        return jsonify({'task': task}), 201
    except Exception as e:
        return jsonify({'error': 'Failed to create task'}), 500

@tasks_bp.route('/<int:task_id>', methods=['GET'])
@jwt_required()
def get_task(task_id):
    """
    Get a single task by ID
    ---
    tags:
      - Tasks
    security:
      - Bearer: []
    parameters:
      - in: path
        name: task_id
        type: integer
        required: true
        description: Task ID
    responses:
      200:
        description: Task details
      401:
        description: Unauthorized
      404:
        description: Task not found
      500:
        description: Server error
    """
    user_id = int(get_jwt_identity())
    
    try:
        task = Task.get_by_id(task_id, user_id)
        
        if not task:
            return jsonify({'error': 'Task not found'}), 404
        
        return jsonify({'task': task}), 200
    except Exception as e:
        return jsonify({'error': 'Failed to fetch task'}), 500

@tasks_bp.route('/<int:task_id>', methods=['PUT', 'PATCH'])
@jwt_required()
def update_task(task_id):
    """
    Update a task
    ---
    tags:
      - Tasks
    security:
      - Bearer: []
    parameters:
      - in: path
        name: task_id
        type: integer
        required: true
        description: Task ID
      - in: body
        name: body
        schema:
          type: object
          properties:
            title:
              type: string
            description:
              type: string
            due_date:
              type: string
              format: date
            priority:
              type: string
              enum: [low, medium, high]
            status:
              type: string
              enum: [todo, inprogress, done]
    responses:
      200:
        description: Task updated successfully
      400:
        description: Validation error
      401:
        description: Unauthorized
      404:
        description: Task not found
      500:
        description: Server error
    """
    user_id = int(get_jwt_identity())
    data = request.get_json()
    
    if not data:
        return jsonify({'error': 'Request body is required'}), 400
    
    update_fields = {}
    
    if 'title' in data:
        update_fields['title'] = data['title']
    if 'description' in data:
        update_fields['description'] = data['description']
    if 'due_date' in data:
        update_fields['due_date'] = data['due_date']
    if 'priority' in data:
        if data['priority'] not in ['low', 'medium', 'high']:
            return jsonify({'error': 'Priority must be low, medium, or high'}), 400
        update_fields['priority'] = data['priority']
    if 'status' in data:
        if data['status'] not in ['todo', 'inprogress', 'done']:
            return jsonify({'error': 'Status must be todo, inprogress, or done'}), 400
        update_fields['status'] = data['status']
    
    try:
        task = Task.update(task_id, user_id, **update_fields)
        
        if not task:
            return jsonify({'error': 'Task not found'}), 404
        
        return jsonify({'task': task}), 200
    except Exception as e:
        return jsonify({'error': 'Failed to update task'}), 500

@tasks_bp.route('/<int:task_id>', methods=['DELETE'])
@jwt_required()
def delete_task(task_id):
    """
    Delete a task
    ---
    tags:
      - Tasks
    security:
      - Bearer: []
    parameters:
      - in: path
        name: task_id
        type: integer
        required: true
        description: Task ID
    responses:
      200:
        description: Task deleted successfully
      401:
        description: Unauthorized
      404:
        description: Task not found
      500:
        description: Server error
    """
    user_id = int(get_jwt_identity())
    
    try:
        deleted = Task.delete(task_id, user_id)
        
        if not deleted:
            return jsonify({'error': 'Task not found'}), 404
        
        return jsonify({'message': 'Task deleted successfully'}), 200
    except Exception as e:
        return jsonify({'error': 'Failed to delete task'}), 500
