from flask import Blueprint, request, jsonify
from service.todo_service import get_all_todo_items, add_new_todo_item

todo_blueprint = Blueprint("todo_blueprint", __name__)

@todo_blueprint.route("/", methods=["GET"])
def get_todos():
    return jsonify(get_all_todo_items())

@todo_blueprint.route("/", methods=["POST"])
def create_todo():
    data = request.get_json()
    return jsonify(add_new_todo_item(data))
