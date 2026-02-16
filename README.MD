# Social Media API v2

A simple **REST API** for managing posts and comments in a social media-style application.\
This project is built with **Django 6.0** and **Django REST Framework (DRF)**, with full **Swagger** documentation.


## 🚀 Features

- Create, list, preview, and retrieve details of posts
- Retrieve comment details
- Proper **404 handling** for non-existing objects
- API documentation with **Swagger** and **Redoc**
- Clear and concise JSON responses
- Validation with meaningful error messages


## 🗂 Project Structure

social_media_api/
├─ api_core/         # Main project folder
│  ├─ urls.py
│  └─ settings.py
├─ api/              # App containing models, serializers, views
│  ├─ models.py
│  ├─ serializers.py
│  ├─ views.py
│  └─ urls.py
├─ venv/             # Virtual environment (ignored in git)
├─ db.sqlite3        # Local database (ignored in git)
├─ manage.py
├─ requirements.txt  # Python dependencies
└─ README.md

---

## 💾 Models

### Post

| Field         | Type          | Description                   |
| ------------- | ------------- | ----------------------------- |
| id            | AutoField     | Primary key                   |
| title         | CharField     | Title of the post             |
| content       | TextField     | Post content                  |
| author\_name  | CharField     | Author of the post            |
| likes\_count  | IntegerField  | Number of likes               |
| is\_published | BooleanField  | Whether the post is published |
| created\_at   | DateTimeField | Auto timestamp                |

### Comment

| Field        | Type          | Description           |
| ------------ | ------------- | --------------------- |
| id           | AutoField     | Primary key           |
| post         | ForeignKey    | Related Post          |
| content      | TextField     | Comment content       |
| author\_name | CharField     | Author of the comment |
| created\_at  | DateTimeField | Auto timestamp        |

---

## 🌐 API Endpoints (clickable)

### Posts

- [List Posts](http://127.0.0.1:8000/api/posts/) – `GET` – List all posts
- [Create Post](http://127.0.0.1:8000/api/posts/create/) – `POST` – Create a new post
- [Post Detail (example id=1)](http://127.0.0.1:8000/api/posts/1/) – `GET` – Retrieve full post details

### Comments

- [Comment Detail (example id=1)](http://127.0.0.1:8000/api/comments/1/) – `GET` – Retrieve full comment details

---

## 📝 Sample Requests & Responses

### 1. List Posts

**GET**``

[
  {
    "id": 1,
    "title": "My first post",
    "content": "Hello world",
    "author_name": "Ali",
    "likes_count": 0,
    "is_published": true,
    "created_at": "2026-02-16T15:12:08Z"
  }
]

### 2. Create Post

**POST**

{
  "title": "New Post",
  "content": "Content here",
  "author_name": "Ali"
}

**Success Response (201)**


{
  "status": "Post created successfully!",
  "id": 2,
  "title": "New Post",
  "author_name": "Ali"
}


**Failure Response (400)**


{
  "error": "Invalid data!"
}


### 3. Post Detail

**GET**

{
  "id": 1,
  "title": "My first post",
  "content": "Hello world",
  "author_name": "Ali",
  "likes_count": 0,
  "is_published": true,
  "created_at": "2026-02-16T15:12:08Z"
}

### 4. Comment Detail

**GET**

{
  "id": 1,
  "post": 1,
  "content": "Nice post!",
  "author_name": "Veli",
  "created_at": "2026-02-16T16:00:00Z"
}

---

## 📄 API Documentation

- [Swagger UI](http://127.0.0.1:8000/swagger/)
- [Redoc](http://127.0.0.1:8000/redoc/)
- [OpenAPI JSON](http://127.0.0.1:8000/swagger.json)

---

## ⚙️ Setup Instructions

1. Clone repository:

git clone https://github.com/khagani.hamidli/social_media_api.git
cd social_media_api

2. Create virtual environment and install dependencies:

python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install -r requirements.txt

3. Run migrations:

python manage.py migrate

4. Create a superuser:

python manage.py createsuperuser

5. Start server:

python manage.py runserver

6. Access endpoints or Swagger UI:

- API: `http://127.0.0.1:8000/api/`
- Swagger: `http://127.0.0.1:8000/swagger/`

---

## 💡 Notes

- All endpoints return proper **HTTP 404** for non-existing objects.
- Validation errors return **HTTP 400** with inline JSON messages.
- Designed for learning and demonstration of **CRUD + API documentation** in Django REST Framework.

---

## 🏗 Tech Stack

- Python 3.14
- Django 6.0
- Django REST Framework (DRF)
- drf-yasg (Swagger/OpenAPI)

---

## 📦 requirements.txt

```
Django==6.0.2
djangorestframework==3.20.0
drf-yasg==1.21.6
PyYAML==6.0
sqlparse==0.4.4
```

> ⚠️ Versions can be adjusted to match your environment. Use `pip freeze > requirements.txt` to update after installing packages.

