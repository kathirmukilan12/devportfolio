# devportfolio
python -m venv .venv  
.venv\Scripts\activate 

pip install Django django-crispy-forms
python manage.py migrate
python manage.py runserver