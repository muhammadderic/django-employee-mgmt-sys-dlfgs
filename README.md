# Employee Management System

## 1. Project Description
A foundational Django web application for employee data management. Currently implemented as a backend system with Django's built-in template rendering, providing a complete server-side CRUD interface. This starter application serves as a base for future feature expansion in employee management.

<p align="center"> <img src="./django-employee-mgmt-sys-dlfgs1.jpeg" alt="Chat Interface" width="45%"> <img src="./django-employee-mgmt-sys-dlfgs2.jpeg" alt="User Search" width="45%"> </p> <p align="center"></p>

## 2. Features
* Complete CRUD operations for employee records
* Django admin interface for data management
* Server-side rendered HTML templates
* SQLite database for development

## 3. Installation Instructions
```bash
git clone https://github.com/muhammadderic/django-employee-mgmt-sys.git
cd backend

python -m venv venv
.\venv\Scripts\activate  # Windows
# or source venv/bin/activate  # Mac/Linux

pip install django
python manage.py migrate
```

## 4. Usage Instructions
```bash
python manage.py runserver
```
Open `http://127.0.0.1:8000` in your browser.

## 5. Project Structure
```
project-name/
│── backend/
    ├── core/
    ├── employee/
    └── manage.py

```

## 6. Dependencies
* Python 3.x
* Django (latest stable version)

## 7. Contributing Guidelines
1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Submit a pull request

## 8. License
This project is licensed under the MIT License.

**Developed by muhammadderic**  
[My GitHub Profile](https://github.com/muhammadderic)