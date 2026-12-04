# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.production")
application = get_asgi_application()
