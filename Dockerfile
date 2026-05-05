FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml .
RUN pip install --no-cache-dir -e .

COPY . .

RUN python manage.py migrate

RUN python manage.py collectstatic --noinput

RUN python manage.py shell -c "from django.contrib.auth.models import User; User.objects.filter(username='admin').exists() or User.objects.create_superuser('admin', 'admin@example.com', 'admin')"

EXPOSE 8000

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]