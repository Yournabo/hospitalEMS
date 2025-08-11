EMS Project (scaffold)
======================

This is a scaffolded Django project created from the provided employee data table image.
It includes an 'employees' app with models reflecting Employee Registration and Salary Information.

How to use:
1. Create and activate a virtualenv
   python -m venv venv
   source venv/bin/activate   # or venv\Scripts\activate on Windows
2. Install requirements
   pip install -r requirements.txt
3. Run migrations and start server
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver


Sample data:
To load sample data run:

    python manage.py loaddata employees/fixtures/sample_data.json

This will create one sample employee, a salary record and a leave request.
