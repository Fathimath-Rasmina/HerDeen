"""
URL configuration for backend project.
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView

from accounts.views import UserViewSet, CustomTokenObtainPairView
from core.views import QuoteViewSet
from prayers.views import PrayerLogViewSet
from dhikr.views import DhikrLogViewSet
from reflection.views import ReflectionLogViewSet
from dashboard.views import DashboardViewSet

# Create router and register viewsets
router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'quotes', QuoteViewSet, basename='quote')
router.register(r'prayers', PrayerLogViewSet, basename='prayer')
router.register(r'dhikr', DhikrLogViewSet, basename='dhikr')
router.register(r'reflections', ReflectionLogViewSet, basename='reflection')
router.register(r'dashboard', DashboardViewSet, basename='dashboard')

urlpatterns = [
    path('admin/', admin.site.urls),

    # API URLs
    path('api/', include(router.urls)),

    # JWT Authentication
    path('api/auth/token/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # DRF default auth (for testing)
    path('api-auth/', include('rest_framework.urls')),
]
