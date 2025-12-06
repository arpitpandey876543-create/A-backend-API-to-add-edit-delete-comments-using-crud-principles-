from flask import Blueprint, request, jsonify
from models import db, Task, Comment

routes = Blueprint("routes", __name__)

@routes.route("/tasks/<int:task_id>/comments", methods=["POST"])
def add_comment(task_id):
    data = request.get_json()
    content = data.get("content")

    if not content:
        return jsonify({"error": "content is required"}), 400

    comment = Comment(task_id=task_id, content=content)
    db.session.add(comment)
    db.session.commit()
    return jsonify(comment.to_dict()), 201


@routes.route("/comments/<int:comment_id>", methods=["PUT"])
def edit_comment(comment_id):
    comment = Comment.query.get(comment_id)
    if not comment:
        return jsonify({"error": "Comment not found"}), 404

    data = request.get_json()
    content = data.get("content")
    if not content:
        return jsonify({"error": "content is required"}), 400

    comment.content = content
    db.session.commit()
    return jsonify(comment.to_dict()), 200


@routes.route("/comments/<int:comment_id>", methods=["DELETE"])
def delete_comment(comment_id):
    comment = Comment.query.get(comment_id)
    if not comment:
        return jsonify({"error": "Comment not found"}), 404

    db.session.delete(comment)
    db.session.commit()
    return jsonify({"message": "Deleted successfully"}), 200


@routes.route("/tasks/<int:task_id>/comments", methods=["GET"])
def get_comments(task_id):
    comments = Comment.query.filter_by(task_id=task_id).all()
    return jsonify([c.to_dict() for c in comments]), 200
