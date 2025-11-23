from django.urls import path
from . import views

urlpatterns = [
    path("student/", views.students),
    path("student/<int:pk>/", views.studentsdetailsview, name="update"),

    path("employee/", views.all.as_view()),
    path("employee/<int:pk>/", views.allemployee.as_view()),

    path("blog/", views.blogview.as_view()),
     path("blog/<int:pk>/", views.blogview1.as_view()),
    path("comments/", views.commentsview.as_view()),
    path("comments/<int:pk>/", views.commentsview1.as_view()),
]
