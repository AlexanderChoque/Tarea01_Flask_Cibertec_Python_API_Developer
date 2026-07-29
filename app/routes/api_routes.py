from flask import Blueprint, jsonify, request
from app.repositories.user_repository import UserRepository

api_bp = Blueprint('api_bp', __name__, url_prefix='/api')

# 1. Listar todos los usuarios en JSON (GET /api/users)
@api_bp.route('/users', methods=['GET'])
def api_get_users():
    users = UserRepository.get_all()
    users_list = [{
        'id': u.id,
        'dni': u.dni,
        'given_name': u.given_name,
        'family_name': u.family_name,
        'email': u.email,
        'phone_number': u.phone_number,
        'address': u.address,
        'created_at': u.created_at.isoformat() if u.created_at else None
    } for u in users]
    return jsonify(users_list), 200

# 2. Obtener un usuario por ID en JSON (GET /api/users/<id>)
@api_bp.route('/users/<int:user_id>', methods=['GET'])
def api_get_user(user_id):
    u = UserRepository.get_by_id(user_id)
    if not u:
        return jsonify({'error': 'Usuario no encontrado'}), 404
    
    user_data = {
        'id': u.id,
        'dni': u.dni,
        'given_name': u.given_name,
        'family_name': u.family_name,
        'email': u.email,
        'phone_number': u.phone_number,
        'address': u.address,
        'created_at': u.created_at.isoformat() if u.created_at else None
    }
    return jsonify(user_data), 200

# 3. Crear un usuario vía JSON (POST /api/users)
@api_bp.route('/users', methods=['POST'])
def api_create_user():
    data = request.get_json()
    if not data or not data.get('dni') or not data.get('email'):
        return jsonify({'error': 'Faltan datos obligatorios (dni, email)'}), 400
    
    try:
        new_user = UserRepository.create(data)
        return jsonify({
            'message': 'Usuario creado exitosamente',
            'user': {
                'id': new_user.id,
                'dni': new_user.dni,
                'given_name': new_user.given_name,
                'family_name': new_user.family_name,
                'email': new_user.email
            }
        }), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# 4. Actualizar un usuario vía JSON (PUT /api/users/<id>)
@api_bp.route('/users/<int:user_id>', methods=['PUT'])
def api_update_user(user_id):
    data = request.get_json()
    updated_user = UserRepository.update(user_id, data)
    if not updated_user:
        return jsonify({'error': 'Usuario no encontrado'}), 404
    
    return jsonify({
        'message': 'Usuario actualizado exitosamente',
        'user': {
            'id': updated_user.id,
            'dni': updated_user.dni,
            'given_name': updated_user.given_name,
            'family_name': updated_user.family_name,
            'email': updated_user.email
        }
    }), 200

# 5. Eliminar un usuario vía JSON (DELETE /api/users/<id>)
@api_bp.route('/users/<int:user_id>', methods=['DELETE'])
def api_delete_user(user_id):
    deleted_user = UserRepository.delete(user_id)
    if not deleted_user:
        return jsonify({'error': 'Usuario no encontrado'}), 404
    
    return jsonify({'message': 'Usuario eliminado exitosamente'}), 200