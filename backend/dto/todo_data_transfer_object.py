class TodoCreateRequest:
    def __init__(self, json_data):
        self.title = json_data.get("title")
