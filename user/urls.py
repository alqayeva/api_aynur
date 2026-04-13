from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from . import views
urlpatterns = [
    # path("login/",obtain_auth_token)
    path('login/',views.login_view),
    path('register/',views.register_view),
]
