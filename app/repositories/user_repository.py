from app.database import db
from app.models.user import User

class UserRepository:
    @staticmethod
    def get_all():
        return User.query.all()

    @staticmethod
    def get_by_id(user_id):
        return User.query.get(user_id)

    @staticmethod
    def create(data):
        user = User(
            dni=data.get('dni'),
            given_name=data.get('given_name'),
            family_name=data.get('family_name'),
            email=data.get('email'),
            phone_number=data.get('phone_number'),
            address=data.get('address')
        )
        db.session.add(user)
        db.session.commit()
        return user

    @staticmethod
    def update(user_id, data):
        user = User.query.get(user_id)
        if user:
            user.dni = data.get('dni', user.dni)
            user.given_name = data.get('given_name', user.given_name)
            user.family_name = data.get('family_name', user.family_name)
            user.email = data.get('email', user.email)
            user.phone_number = data.get('phone_number', user.phone_number)
            user.address = data.get('address', user.address)
            db.session.commit()
        return user

    @staticmethod
    def delete(user_id):
        user = User.query.get(user_id)
        if user:
            db.session.delete(user)
            db.session.commit()
        return user