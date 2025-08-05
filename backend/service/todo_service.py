# 데이터 접근 계층의 함수들 import
from dao.todo_data_access import (
    fetch_all_todo_items,      # 모든 할 일 조회
    insert_todo_item,          # 할 일 추가
    delete_todo_item,          # 할 일 삭제
    update_todo_to_completed,  # 할 일 완료 처리
    update_content_by_id       # 할 일 내용 업데이트
)


# 모든 할 일 아이템을 조회하는 서비스 함수
def get_all_todo_items():
    # DAO 계층의 fetch_all_todo_items 함수 호출하여 결과 반환
    return fetch_all_todo_items()


# 새로운 할 일 아이템을 추가하는 서비스 함수
def add_new_todo_item(todo_data):
    # 요청 데이터에서 "title" 키의 값 추출
    title = todo_data.get("title")
    # DAO 계층의 insert_todo_item 함수 호출하여 결과 반환
    return insert_todo_item(title)

# 지정된 ID의 할 일을 삭제하는 서비스 함수
def delete_todo_item_by_id(todo_id):
    # DAO 계층의 delete_todo_item 함수 호출하여 결과 반환
    return delete_todo_item(todo_id)

# 지정된 ID의 할 일을 완료 상태로 변경하는 서비스 함수
def mark_todo_as_completed(todo_id):
    # DAO 계층의 update_todo_to_completed 함수 호출하여 결과 반환
    return update_todo_to_completed(todo_id)

# 지정된 ID의 할 일 내용만 업데이트하는 서비스 함수
def update_todo_content_only(todo_id, content):
    # DAO 계층의 update_content_by_id 함수 호출하여 결과 반환
    return update_content_by_id(todo_id, content)