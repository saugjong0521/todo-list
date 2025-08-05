# 애플리케이션 설정을 담는 클래스
class Config:
    # SQLite 데이터베이스 파일 경로 설정
    SQLALCHEMY_DATABASE_URI = "sqlite:///todos.db"
    # SQLAlchemy의 객체 변경 추적 기능 비활성화 (성능 향상)
    SQLALCHEMY_TRACK_MODIFICATIONS = False