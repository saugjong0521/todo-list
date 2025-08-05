# Flask-SQLAlchemy ORM import
from flask_sqlalchemy import SQLAlchemy

# SQLAlchemy 데이터베이스 객체 생성
database = SQLAlchemy()

# Todo 관련 클래스들을 묶는 네임스페이스 클래스
class Todo:
    # 할 일 아이템을 나타내는 데이터베이스 모델 클래스
    class TodoItem(database.Model):
        # 데이터베이스 테이블 이름 지정
        __tablename__ = "todo_items"
        # 기본키 컬럼 - 자동 증가하는 정수
        id = database.Column(database.Integer, primary_key=True)
        # 제목 컬럼 - 최대 255자 문자열, 비어있을 수 없음
        title = database.Column(database.String(255), nullable=False)
        # 내용 컬럼 - 긴 텍스트, 비어있어도 됨
        content = database.Column(database.Text, nullable=True)
        # 완료 여부 컬럼 - 불린값, 기본값은 False
        is_completed = database.Column(database.Boolean, default=False)

        # 객체를 딕셔너리로 변환하는 메서드
        def to_dictionary(self):
            # 모든 속성을 딕셔너리 형태로 반환
            return {
                "id": self.id,          # ID 값
                "title": self.title,    # 제목 값
                "content": self.content, # 내용 값
                "is_completed": self.is_completed  # 완료 여부 값
            }