from flask_sqlalchemy import SQLAlchemy

database = SQLAlchemy()

class Todo:
    class TodoItem(database.Model):
        __tablename__ = "todo_items"
        id = database.Column(database.Integer, primary_key=True)
        title = database.Column(database.String(255), nullable=False)
        is_completed = database.Column(database.Boolean, default=False)

        def to_dictionary(self):
            return {
                "id": self.id,
                "title": self.title,
                "is_completed": self.is_completed
            }
