# 데이터베이스 모델과 데이터베이스 객체 import
from model.todo_model import Todo, database

# 모든 할 일 아이템을 조회하는 함수
def fetch_all_todo_items():
    # 데이터베이스에서 모든 TodoItem 레코드 조회
    todo_items = Todo.TodoItem.query.all()
    # 각 아이템을 딕셔너리로 변환하여 리스트로 반환
    return [item.to_dictionary() for item in todo_items]

# 새로운 할 일 아이템을 데이터베이스에 추가하는 함수
def insert_todo_item(title):
    # 제목을 가진 새 TodoItem 객체 생성
    new_todo = Todo.TodoItem(title=title)
    # 데이터베이스 세션에 새 객체 추가
    database.session.add(new_todo)
    # 변경사항을 데이터베이스에 커밋
    database.session.commit()
    # 생성된 객체를 딕셔너리로 변환하여 반환
    return new_todo.to_dictionary()

# 지정된 ID의 할 일 아이템을 삭제하는 함수
def delete_todo_item(todo_id):
    # ID로 할 일 아이템 조회
    todo = Todo.TodoItem.query.get(todo_id)
    # 아이템이 존재하는 경우
    if todo:
        # 데이터베이스 세션에서 객체 삭제
        database.session.delete(todo)
        # 변경사항을 데이터베이스에 커밋
        database.session.commit()
        # 삭제 성공을 의미하는 True 반환
        return True
    # 아이템이 존재하지 않는 경우 False 반환
    return False

# 지정된 ID의 할 일을 완료 상태로 업데이트하는 함수
def update_todo_to_completed(todo_id):
    # ID로 할 일 아이템 조회
    todo = Todo.TodoItem.query.get(todo_id)
    # 아이템이 존재하는 경우
    if todo:
        # 완료 상태를 True로 설정
        todo.is_completed = True
        # 변경사항을 데이터베이스에 커밋
        database.session.commit()
        # 업데이트 성공을 의미하는 True 반환
        return True
    # 아이템이 존재하지 않는 경우 False 반환
    return False

# 지정된 ID의 할 일 내용을 업데이트하는 함수
def update_content_by_id(todo_id, content):
    # ID로 할 일 아이템 조회
    todo = Todo.TodoItem.query.get(todo_id)
    # 아이템이 존재하는 경우
    if todo:
        # 내용을 새로운 값으로 설정
        todo.content = content
        # 변경사항을 데이터베이스에 커밋
        database.session.commit()
        # 업데이트 성공을 의미하는 True 반환
        return True
    # 아이템이 존재하지 않는 경우 False 반환
    return False