from django.contrib import admin
from django.urls import include, path
import tasks.views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', tasks.views.home_page),
    path('add/task', tasks.views.add_task),
    path('complete/<int:task_id>', tasks.views.complete_task),
    path('accounts/', include('django.contrib.auth.urls')),
]
