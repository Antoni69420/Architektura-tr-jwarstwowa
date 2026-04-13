from flask import Flask, request, jsonify
from repository import UserRepository
from services import UserService

app = Flask(__name__)
repo = UserRepository()
service = UserService(repo)

@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(service.list_users()), 200

@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = service.get_user(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user), 200

@app.route('/users', methods=['POST'])
def create_user():
    data = request.json
    if not data or not service.validate_user_data(data):
        return jsonify({"error": "Invalid data"}), 400
    return jsonify(service.create_user(data)), 201

@app.route('/users/<int:user_id>', methods=['PATCH'])
def update_user(user_id):
    data = request.json
    if not data or not service.validate_user_data(data, partial=True):
        return jsonify({"error": "Invalid data"}), 400
    
    updated_user = service.update_user(user_id, data)
    if not updated_user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(updated_user), 200

@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if service.delete_user(user_id):
        return '', 204
    return jsonify({"error": "User not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)