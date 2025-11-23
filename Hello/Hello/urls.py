"""
URL configuration for Hello project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
# Web Application endpoint
    path('', include('Home.urls')),
    # what this means every path goes like this, means it just take it to the Home.urls 
    # & whatever the first name, they will show in the link

# API  endpoint
    path("api/v1/", include('api.urls')),
 #   path("employee/v1/", include('employee.urls')),

    # what this means every path goes through Hello.urls, & it should have api/v1/ in the begining
    path("blogs/v1/", include('Home.urls')),
    path("comments/v21/", include('Home.urls')),
]
