"""
URL configuration for api_core project.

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
from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

from rest_framework import permissions # for drf_yasg permissions

from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
   openapi.Info(
      title="Social Media API",
      default_version='v1',
      description="API documentation for Social Media API v2",
      contact=openapi.Contact(email=""),
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)


def home_index(request):
    html = """
<h1>Welcome to Social Media API</h1>
    <ul>
        <li><a href="/api/posts/">Post List</a></li>
        <li><a href="/api/posts/create/">Create Post</a></li>
        <li><a href="/api/comments/1/">Comment Detail (example id=1)</a></li>
        <li><a href="/swagger/">Swagger UI</a></li>
        <li><a href="/redoc/">Redoc UI</a></li>
    </ul>
"""
    return HttpResponse(html)


urlpatterns = [
    # homepage
    path("", home_index),

    path('admin/', admin.site.urls),
    path("api/", include("api.urls")),

    # Swagger / Redoc
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    path('swagger.json', schema_view.without_ui(cache_timeout=0), name='schema-json'),

]
