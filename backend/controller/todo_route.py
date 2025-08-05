# Flask의 Blueprint, request, jsonify import
from flask import Blueprint, request, jsonify
# todo 관련 서비스 함수들 import
from service.todo_service import (
    get_all_todo_items,        # 모든 할 일 조회
    add_new_todo_item,         # 새 할 일 추가
    delete_todo_item_by_id,    # ID로 할 일 삭제
    update_todo_content_only,  # 할 일 내용만 업데이트
)

# todo 관련 라우트를 그룹화하는 Blueprint 생성
todo_blueprint = Blueprint("todo_blueprint", __name__)


# "/" 경로로 GET 요청 시 실행되는 함수
@todo_blueprint.route("/", methods=["GET"])
def get_todos():
    # 모든 할 일 목록을 JSON으로 반환
    return jsonify(get_all_todo_items())


# "/" 경로로 POST 요청 시 실행되는 함수
@todo_blueprint.route("/", methods=["POST"])
def create_todo():
    # 요청 본문에서 JSON 데이터 추출
    data = request.get_json()
    # 새 할 일 추가 후 결과를 JSON으로 반환
    return jsonify(add_new_todo_item(data))

# "/<int:todo_id>" 경로로 DELETE 요청 시 실행되는 함수
@todo_blueprint.route("/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    # 지정된 ID의 할 일 삭제 시도
    result = delete_todo_item_by_id(todo_id)
    # 삭제 성공 시
    if result:
        # 성공 메시지와 200 상태코드 반환
        return jsonify({"message": "삭제 성공", "id": todo_id}), 200
    # 삭제 실패 시 (해당 ID 없음)
    else:
        # 에러 메시지와 404 상태코드 반환
        return jsonify({"error": "해당 ID의 항목 없음"}), 404

# "/<int:todo_id>/complete" 경로로 PATCH 요청 시 실행되는 함수
@todo_blueprint.route("/<int:todo_id>/complete", methods=["PATCH"])
def complete_todo(todo_id):
    # 완료 처리 함수를 동적으로 import
    from service.todo_service import mark_todo_as_completed
    # 지정된 ID의 할 일을 완료 상태로 변경
    result = mark_todo_as_completed(todo_id)
    # 완료 처리 성공 시
    if result:
        # 성공 메시지 반환
        return jsonify({"message": "완료 처리됨", "id": todo_id})
    # 완료 처리 실패 시 (해당 ID 없음)
    else:
        # 에러 메시지와 404 상태코드 반환
        return jsonify({"error": "해당 ID 없음"}), 404

# "/<int:todo_id>/content" 경로로 PATCH 요청 시 실행되는 함수
@todo_blueprint.route("/<int:todo_id>/content", methods=["PATCH"])
def update_todo_content(todo_id):
    # 요청 본문에서 JSON 데이터 추출
    data = request.get_json()
    # "content" 키의 값 추출, 없으면 빈 문자열
    content = data.get("content", "")

    # 지정된 ID의 할 일 내용 업데이트
    updated = update_todo_content_only(todo_id, content)
    # 업데이트 성공 시
    if updated:
        # 성공 메시지와 200 상태코드 반환
        return jsonify({"message": "Content updated"}), 200
    # 업데이트 실패 시 (해당 ID 없음)
    else:
        # 에러 메시지와 404 상태코드 반환
        return jsonify({"error": "Todo not found"}), 404