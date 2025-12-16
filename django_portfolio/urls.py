
from django.contrib import admin
from django.urls import path, include

from django.conf.urls.static import static
from django.conf import settings

from portfolio import views
from rest_framework import routers
from portfolio.api import ProjectViewSet

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',  views.home),
    path('contact/', views.contact, name='contact'),
    path('blog/', include('blog.urls'))
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Register API routes
router = routers.DefaultRouter()
router.register(r'projects', ProjectViewSet, basename='projects')
urlpatterns += [path('api/', include(router.urls)), path('api-auth/', include('rest_framework.urls'))]
