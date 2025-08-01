"""
URL configuration for myproject project.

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
from django.urls import path
from myapp.views import test_route,add_new_user,get_user,add_new_todo,delete_todo

urlpatterns = [
    path('admin/', admin.site.urls),
    path("test_route/",test_route),
    path("add_user",add_new_user),
    path("get_user",get_user),
    path("add_todo",add_new_todo),
    path("delete_todo",delete_todo)
]
