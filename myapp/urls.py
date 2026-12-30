from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('', views.index, name='index'),
    path("base/", views.base, name="base"),
    path("job/", views.job, name="job"),
    path("dash/", views.dash, name="dash"),
    path("create/", views.create, name="create"),
    path("post/", views.post, name="post"),
    path("thanks/", views.thanks, name="thanks"),
    path("form/", views.form, name="form"),
    path("user/", views.user, name="user"),
]