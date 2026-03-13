from django.urls import path
from . import views

urlpatterns = [
    path('verify/', views.verify_certificate, name='verify'),
    path('certificate/<uuid:cert_id>/', views.certificate_detail, name='certificate_detail'),
    path('download/<uuid:cert_id>/', views.download_certificate, name='download_certificate'),
]
