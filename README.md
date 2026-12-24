# CrossFitCherryCreek

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py test
python manage.py runserver
```

## Push to GitHub
Create an empty repository named CrossFitCherryCreek, then:

```bash
git init
git add .
git status      # confirm no .env, db.sqlite3 or uploads are listed
git commit -m "Week 1: Django project setup, apps, base templates and accounts"
git branch -M main
git remote add origin https://github.com/Jemeet-2783/CrossFitCherryCreek.git
git push -u origin main
```
