from django.contrib import admin
from django.urls import path
from jobs.views import home, categories, job_detail

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('categories/', categories, name='categories'),
    path('job/', job_detail, name='job_detail')
    ]