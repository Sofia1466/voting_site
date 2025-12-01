from django.urls import path
from . import views

urlpatterns = [
    path('', views.poll_list, name='poll_list'),
    path('poll/<int:pk>/', views.poll_detail, name='poll_detail'),
    path('poll/<int:pk>/vote/', views.poll_vote, name='poll_vote'),
    path('poll/<int:pk>/results/', views.poll_results, name='poll_results'),
    path('poll/create/', views.poll_create, name='poll_create'),
    path('poll/<int:pk>/choice/add/', views.choice_add, name='choice_add'),
]
