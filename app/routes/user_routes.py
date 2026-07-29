from flask import Blueprint, render_template, request, redirect, url_for
from app.repositories.user_repository import UserRepository

user_bp = Blueprint('user_bp', __name__)

# Página principal (Home)
@user_bp.route('/', methods=['GET'])
def home():
    return render_template('home.html')

# Listar usuarios (GET /users)
@user_bp.route('/users', methods=['GET'])
def list_users():
    users = UserRepository.get_all()
    return render_template('index.html', users=users)

# Formulario para crear usuario (GET /users/new) y Guardar (POST /users)
@user_bp.route('/users/new', methods=['GET'])
def new_user_form():
    return render_template('create_user.html')

@user_bp.route('/users', methods=['POST'])
def create_user():
    data = {
        'dni': request.form.get('dni'),
        'given_name': request.form.get('given_name'),
        'family_name': request.form.get('family_name'),
        'email': request.form.get('email'),
        'phone_number': request.form.get('phone_number'),
        'address': request.form.get('address')
    }
    UserRepository.create(data)
    return redirect(url_for('user_bp.list_users'))

# Obtener un usuario específico por ID - Vista Jinja2 (GET /users/<id>)
@user_bp.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = UserRepository.get_by_id(user_id)
    if not user:
        return "Usuario no encontrado", 404
    return render_template('user_detail.html', user=user)

# Formulario de actualización (GET /users/<id>/edit) y Actualizar (POST /users/<id>)
@user_bp.route('/users/<int:user_id>/edit', methods=['GET'])
def edit_user_form(user_id):
    user = UserRepository.get_by_id(user_id)
    if not user:
        return "Usuario no encontrado", 404
    return render_template('edit_user.html', user=user)

@user_bp.route('/users/<int:user_id>', methods=['POST'])
def update_user(user_id):
    data = {
        'dni': request.form.get('dni'),
        'given_name': request.form.get('given_name'),
        'family_name': request.form.get('family_name'),
        'email': request.form.get('email'),
        'phone_number': request.form.get('phone_number'),
        'address': request.form.get('address')
    }
    UserRepository.update(user_id, data)
    return redirect(url_for('user_bp.list_users'))

# Eliminar usuario (POST /users/<id>/delete)
@user_bp.route('/users/<int:user_id>/delete', methods=['POST'])
def delete_user(user_id):
    UserRepository.delete(user_id)
    return redirect(url_for('user_bp.list_users'))

# Vista para consumir la API desde el frontend con HTMX
@user_bp.route('/consume-api', methods=['GET'])
def consume_api_view():
    return render_template('consume_api.html')