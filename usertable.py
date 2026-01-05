from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory user data storage (simulating a database)
users = {}

# Route to create a new user
@app.route('/user', methods=['POST'])
def create_user():
    user_data = request.get_json()  # Get user data from JSON
    user_id = user_data.get('id')
    
    if user_id in users:
        return jsonify({"message": "User already exists!"}), 400
    
    users[user_id] = user_data  # Save user data
    return jsonify({"message": "User created successfully!"}), 201

# Route to read user info
@app.route('/user/<user_id>', methods=['GET'])
def get_user(user_id):
    user = users.get(user_id)
    if user:
        return jsonify(user), 200
    return jsonify({"message": "User not found!"}), 404

# Route to update user info
@app.route('/user/<user_id>', methods=['PUT'])
def update_user(user_id):
    user = users.get(user_id)
    if not user:
        return jsonify({"message": "User not found!"}), 404
    
    user_data = request.get_json()  # Get updated data from request
    users[user_id] = user_data  # Update user info
    return jsonify({"message": "User updated successfully!"}), 200

# Route to delete a user
@app.route('/user/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id in users:
        del users[user_id]  # Remove the user from storage
        return jsonify({"message": "User deleted successfully!"}), 200
    return jsonify({"message": "User not found!"}), 404

if __name__ == '__main__':
    app.run(debug=True)
