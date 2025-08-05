from dao.todo_data_access import fetch_all_todo_items, insert_todo_item

def get_all_todo_items():
    return fetch_all_todo_items()

def add_new_todo_item(todo_data):
    title = todo_data.get("title")
    return insert_todo_item(title)
