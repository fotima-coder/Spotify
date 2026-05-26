from django.urls import path
from .views import *

urlpatterns = [
    path('qoshiqchi/',QoshiqchiListApiView.as_view(),name='qoshiqchi'),
    path('qoshiqchi-create/',QoshiqchiCreateApiView.as_view(),name='qoshiqchi_create'),
    path('qoshiqchi-update/<int:pk>/',QoshiqchiUpdateApiView.as_view(),name='qoshiqchi_update'),
    path('qoshiqchi-delete/<int:pk>/',QoshiqchiDeleteApiView.as_view(),name='qoshiqchi_delete'),
]