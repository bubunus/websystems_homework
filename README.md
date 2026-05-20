# Django Task Tracker

A simple task tracking web app built with Django. Users can log in, add tasks, view their incomplete tasks, and mark them as done.

## Requirements

- Python 3.10+
- pip

## Setup

1. Clone or download the project and navigate into the folder:

```bash
cd django_task_tracker
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Apply database migrations:

```bash
python manage.py migrate
```

5. Create a user account:

```bash
python manage.py createsuperuser
```

6. Start the development server:

```bash
python manage.py runserver
```

7. Open your browser and go to:

```
http://127.0.0.1:8000
```

## Usage

- Log in with the account you created
- Add tasks using the form at the top
- Click **Mark as completed** next to a task to remove it from your list
- Click **Logout** when done
