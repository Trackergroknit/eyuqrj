# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class TransactionsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.transactions"
    verbose_name = _("Transactions")
