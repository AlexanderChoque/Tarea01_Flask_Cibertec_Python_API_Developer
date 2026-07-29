from flask import Blueprint, jsonify, request
from app.repositories.user_repository import UserRepository

api_bp = Blueprint('api_bp', __name__, url_prefix='/api')

# Endpoint 1: Retorna todos los usuarios (GET /api/users)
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

# Endpoint 3: Busca usuarios por nombre (GET /api/users/search?given_name=Juan)
@api_bp.route('/users/search', methods=['GET'])
def api_search_users():
    name_query = request.args.get('given_name', '')
    # Filtrar usuarios por nombre usando SQLAlchemy
    from app.models.user import User
    users = User.query.filter(User.given_name.ilike(f"%{name_query}%")).all()
    
    users_list = [{
        'id': u.id,
        'dni': u.dni,
        'given_name': u.given_name,
        'family_name': u.family_name,
        'email': u.email,
        'phone_number': u.phone_number,
        'address': u.address
    } for u in users]
    return jsonify(users_list), 200

# Endpoint 2: Retorna un usuario específico por ID (GET /api/users/<id>)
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