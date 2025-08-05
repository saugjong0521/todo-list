# Flask 웹 프레임워크 import
from flask import Flask
# CORS(Cross-Origin Resource Sharing) 설정을 위한 import
from flask_cors import CORS
# todo 관련 라우트 블루프린트 import
from controller.todo_route import todo_blueprint
# 데이터베이스 객체 import
from model.todo_model import database
# 애플리케이션 설정 클래스 import
from config.application_config import Config

# Flask 애플리케이션 인스턴스 생성
app = Flask(__name__)
# Config 클래스의 설정을 Flask 앱에 적용
app.config.from_object(Config)

# CORS 설정 - 다른 도메인에서의 API 호출 허용
CORS(app)
# URL 끝의 슬래시(/) 처리를 엄격하지 않게 설정
app.url_map.strict_slashes = False

# 데이터베이스를 Flask 앱과 연결 (초기화)
database.init_app(app)

# Flask 애플리케이션 컨텍스트 내에서 데이터베이스 작업 수행
with app.app_context():
    # 기존 모든 테이블 삭제
    database.drop_all()
    # 새로운 테이블 생성
    database.create_all()

# todo 관련 라우트를 "/todos" 경로 접두사로 등록
app.register_blueprint(todo_blueprint, url_prefix="/todos")

# 스크립트가 직접 실행될 때만 실행되는 조건문
if __name__ == "__main__":
    # 디버그 모드로 Flask 앱 실행
    app.run(debug=True)