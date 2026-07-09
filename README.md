# 🎓 Course Management System

A Django web application for managing online courses with students, teachers, authentication, email notifications and role based permissions.

---

## 🚀 Features

### 👤 Authentication

- User registration
- Login
- Logout
- Change password
- Password reset using email token
- Custom User Model
- Email notifications

---

## 👥 User Roles

The system has two types of users:

### 🎓 Student

Students can:

- Create account
- Login
- View available courses
- Register for courses
- Cancel course registration
- View personal dashboard with registered courses
- Receive email reminder before course starts

---

### 👨‍🏫 Teacher

Teachers can:

- Register as teacher
- Wait for admin approval
- Create courses after approval
- Edit own courses
- Delete own courses
- View registered students for each course

Teacher accounts are blocked until admin confirmation.

---

## 🛡 Admin Approval System

When a teacher registers:

1. Admin receives email notification
2. Email contains approval link
3. Admin can:
   - Approve teacher
   - Reject teacher

Only approved teachers can access teacher features.

---

## 📚 Courses

Course model includes:

- Title
- Teacher
- Hours
- Start date
- Registered students

Teachers manage courses.

Students register/unregister themselves.

---

## 📧 Email Features

Email system includes:

- Welcome email after student registration
- Teacher approval request email
- Password reset email with secure token
- Course reminder email before start date

Development email backend:

```python
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

Emails are displayed in terminal.

---

## 🛠 Technologies

- Python 3
- Django 4
- SQLite3
- Django Authentication
- Custom User Model
- Django Email System
- HTML
- CSS

---

## 📂 Project Structure

```
Course Management System

├── Django_Forms
│   ├── settings.py
│   ├── urls.py
│
├── Django
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── templates
│
├── users
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── templates
│
├── templates
│   └── base.html
│
├── manage.py
├── requirements.txt
└── db.sqlite3
```

---

## ⚙️ Installation

Clone repository:

```bash
git clone <repository-url>
```

Open project:

```bash
cd project-folder
```

Create virtual environment:

```bash
python -m venv env
```

Activate environment:

Windows:

```bash
env\Scripts\activate
```

Install packages:

```bash
pip install -r requirements.txt
```

---

## 🗄 Database Setup

Create migrations:

```bash
python manage.py makemigrations
```

Apply migrations:

```bash
python manage.py migrate
```

---

## 👑 Create Admin

```bash
python manage.py createsuperuser
```

---

## ▶️ Run Project

```bash
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000/
```

---

## 🔑 Main URLs

Home:

```
/
```

Login:

```
/login_user/
```

Register:

```
/register_user/
```

Courses:

```
/courses/
```

Student dashboard:

```
/student/
```

Teacher dashboard:

```
/teacher/
```

Admin:

```
/admin/
```

---

## ✨ UI

- Custom HTML templates
- Shared base template
- Responsive cards
- Styled buttons
- Tables
- Navigation menu

---

## Author

Created by Davit Nikolaishvili