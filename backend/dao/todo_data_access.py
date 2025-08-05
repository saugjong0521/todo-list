from model.todo_model import Todo, database

def fetch_all_todo_items():
    todo_items = Todo.TodoItem.query.all()
    return [item.to_dictionary() for item in todo_items]

def insert_todo_item(title):
    new_todo = Todo.TodoItem(title=title)
    database.session.add(new_todo)
    database.session.commit()
    return new_todo.to_dictionary()
