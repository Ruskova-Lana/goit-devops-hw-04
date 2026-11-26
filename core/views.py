from django.db import connection
from django.http import HttpResponse


def index(request):
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT version();")
            db_version = cursor.fetchone()[0]
        db_status = f"Connected to PostgreSQL: {db_version}"
    except Exception as exc:  # noqa: BLE001
        db_status = f"Database connection error: {exc}"

    html = f"""
    <html>
      <head><title>Django + PostgreSQL + Nginx</title></head>
      <body style="font-family: sans-serif; margin: 40px;">
        <h1>Hello from Django in Docker!</h1>
        <p>Served via Nginx reverse proxy.</p>
        <p><strong>{db_status}</strong></p>
      </body>
    </html>
    """
    return HttpResponse(html)
