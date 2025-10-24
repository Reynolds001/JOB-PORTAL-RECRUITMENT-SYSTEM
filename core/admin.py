from django.contrib import admin

# Register your models here.
from .models import job, application

admin.site.register(job)
admin.site.register(application)