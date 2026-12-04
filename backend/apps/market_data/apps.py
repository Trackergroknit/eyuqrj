# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class MarketDataConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.market_data"
    verbose_name = _("Market data")
