from django.urls import path
from . import views

app_name = 'pybo'

urlpatterns = [
    path('', views.index, name = 'index'), #path(mapping할 url / mapping될 function / 별칭)
    path('<int:question_id>/', views.detail, name = 'detail'),
    path('answer/create/<int:question_id>/', views.answer_create, name='answer_create'),
]

"""
Generic View
    path('', views.IndexView.as_view()),
    path('<int:pk>/', views.DetailView.as_view()),

"""