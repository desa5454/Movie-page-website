"""
URL configuration for Class project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from Section.views import home,movie_detail,catagory,admins,movie_edit,genre_edit

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home,name='home_url'),
    path('movie_detail/<int:id>',movie_detail,name='movie_detail_url'),
    path('catagory/<int:genre_id>/', catagory, name='catagory_url'),
    path('admins/',admins,name='admins_url'),
    path('movie_edit/',movie_edit,name='movie_edit_url'),
    path('genre_edit/',genre_edit,name='genre_edit_url'),

]



if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
