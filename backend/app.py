from flask import Flask
from flask_cors import CORS
from controller.todo_route import todo_blueprint
from model.todo_model import database
from config.application_config import Config

app = Flask(__name__)
app.config.from_object(Config)

CORS(app)
app.url_map.strict_slashes = False

database.init_app(app)  # ✅ 먼저 app과 연결하고

# ✅ 여기서 컨텍스트 진입 후 테이블 생성
with app.app_context():
    database.create_all()

# ✅ 이후 blueprint 등록
app.register_blueprint(todo_blueprint, url_prefix="/todos")

if __name__ == "__main__":
    app.run(debug=True)
