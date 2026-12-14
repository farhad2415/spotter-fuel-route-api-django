from django.contrib import admin
from django.urls import path

from routes.views import route_view

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/route/", route_view),
]