from fastapi import FastAPI, HTTPException


# khởi tạo ứng dụng
app = FastAPI(
    title="hệ thống và lấy danh sách sách",
    version="1.0.0"
)


# dữ liệu ban đầu
books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019
    }
]


# check health
@app.get("/health", tags=["Check health app"])
def check_health() -> dict:
    return {
        "message": "Library API is running"
    }


@app.get("/books", tags=["Quản lý sách"])
def get_books():

    if not books:
        return {
            "message": "Hiện tại chưa có sách nào",
            "data": []
        }

    return {
        "message": "Danh sách sách hiện tại",
        "data": books
    }
