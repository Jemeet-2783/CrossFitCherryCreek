# CrossFitCherryCreek

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_demo
python manage.py test
python manage.py runserver
```

## Push to GitHub
From the existing repository folder:

```bash
git add .
git status      # no .env, db.sqlite3, venv or uploads
git commit -m "Week 2: complete public website content and images"
git push
```
