# Django Blog API Project

A simple Blog REST API project built using Django and Django REST Framework (DRF).

## Features

- Create Blog Posts
- View All Blog Posts
- View Single Blog Post
- Update Blog Posts
- Delete Blog Posts
- JWT Authentication
- User Registration API
- Protected Routes using Token Authentication

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite3
- JWT Authentication
- Postman

## API Endpoints

### Get All Posts

GET /

### Create Post

POST /

### Update Post

PUT /update/<id>

### Delete Post

DELETE /postdel/<id>

### Get Single Post

GET /post/<id>

### Register User

POST /register/

### Get JWT Token

POST /api/token/

## Authentication

JWT Authentication is used to protect APIs.

Add token in headers:

Authorization: Bearer your_access_token

## Setup Instructions

1. Clone the repository
2. Create virtual environment
3. Install dependencies

pip install -r requirements.txt

4. Run migrations

python manage.py migrate

5. Start server

python manage.py runserver

## Author

Jagrati Sahu
