from django.contrib import admin
from django.apps import apps
from django.contrib.admin.sites import AlreadyRegistered
from.models import *

for model in apps.get_models():
    try:
        admin.site.register(model)
    except admin.sites.AlreadyRegistered:
        pass
