# 할 일 생성 요청 데이터를 처리하는 DTO(Data Transfer Object) 클래스
class TodoCreateRequest:
    # 생성자 - JSON 데이터를 받아서 객체 초기화
    def __init__(self, json_data):
        # JSON 데이터에서 "title" 키의 값을 추출하여 title 속성에 저장
        self.title = json_data.get("title")