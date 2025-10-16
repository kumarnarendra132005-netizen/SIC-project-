from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('feedback/', views.feedback_form, name='feedback_form'),
    path('thankyou/', views.thank_you, name='thank_you'),
    path('recent-feedbacks/', views.recent_feedbacks, name='recent_feedbacks'),  # new
]
