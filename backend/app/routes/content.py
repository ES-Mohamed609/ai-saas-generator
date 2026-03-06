from flask import Blueprint, request, jsonify
from app.services.ai_service import generate_content

content_bp = Blueprint("content", __name__, url_prefix="/content")


@content_bp.route("/test", methods=["GET"])
def test_content():
    return jsonify({"message": "Content route working"})


@content_bp.route("/generate", methods=["POST"])
def generate():

    data = request.get_json()
    prompt = data.get("prompt")

    if not prompt:
        return jsonify({"error": "Prompt is required"}), 400

    result = generate_content(prompt)

    return jsonify({
        "generated_text": result
    })
