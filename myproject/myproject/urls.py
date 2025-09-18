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
# from django.contrib import admin
# from django.urls import path
# from myapp import views

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path("one/",views.home),
#     path("fan/",views.fan),
#     path("admin/",views.admin),
#     path("login/",views.login),
#     path("order/",views.product),
#     path('register/',views.Register),
#     path("job/",views.job_application_view),
#     path("book/",views.book_appointment,name='book_appointment'),
#     path("success/",views.success,name="success"),
#     path("display/",views.display)
# ]


from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drfapp import views
# from midapp import views

router = DefaultRouter()
router.register(r'students',views.StudentViewSet)

urlpatterns = [
    path('', include(router.urls)),
    # path("view/",views.index)
]