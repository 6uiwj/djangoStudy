from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls), #path(url경로, 호출할 뷰 함수)
    path('pybo/', include('pybo.urls')),
]
