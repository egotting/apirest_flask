from src.domain.service.UserService import add_user
from src.domain.service.UserService import get_users
from src.domain.service.UserService import update_user
from src.domain.service.UserService import delete_user
from src.domain.service.UserService import get_bid

from flask import Flask, request, jsonify
from flask_classful import FlaskView, route

app = Flask(__name__)


class UserController(FlaskView):
    route_base = '/'

    @route('/users', methods=['POST'])
    def post_user(self):
        novo_user = request.get_json()
        add_user(novo_user)
        return jsonify({"message": "User created"}), 201

    @route('/users', methods=['GET'])
    def get_users(self):
        return jsonify([get_users()]), 200

    @route('/users/<int:id>', methods=['GET'])
    def get_uniq_user(self):
        user_id = int(request.args.get('id'))
        user = get_bid(user_id)
        if user:
            return jsonify(user), 200
        return jsonify({"error": "User not found"}), 404

    @route('/users/<int:id>', methods=['DELETE'])
    def delete_user(self):
        user_id = int(request.args.get('id'))
        if user_id is None:
            return jsonify(message="erro ao deletar")
        delete_user(user_id)
        return jsonify(message="deletado com sucesso"), 200

    @route('/users/<int:id>', methods=['PUT'])
    def put_user(self):
        user_id = int(request.args.get('id'))
        user_atualizado = request.get_json()
        if user_id is None:
            return jsonify(message="erro ao atualizar")
        update_user(user_id, user_atualizado)
        return jsonify(message="atualizado com sucesso"), 200
