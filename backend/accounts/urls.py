from django.urls import path
from .views import SignupView, LoginView
from . import views


urlpatterns = [
    path('signup/', SignupView.as_view(), name='signup-api'),
     path('login/', LoginView.as_view(), name='login'),  # 👈 New
     path("users/", views.UserListView.as_view(), name="user-list"),
]