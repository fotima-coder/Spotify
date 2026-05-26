from rest_framework import generics
from .models import *
from .serializers import QoshiqciSerializer


class QoshiqchiListApiView(generics.ListAPIView):
    queryset = Qoshiq.objects.all()
    serializer_class = QoshiqciSerializer


class QoshiqchiCreateApiView(generics.CreateAPIView):
    queryset = Qoshiq.objects.all()
    serializer_class = QoshiqciSerializer

class QoshiqchiUpdateApiView(generics.UpdateAPIView):
    queryset = Qoshiq.objects.all()
    serializer_class = QoshiqciSerializer

class QoshiqchiDeleteApiView(generics.DestroyAPIView):
    queryset = Qoshiq.objects.all()
    serializer_class = QoshiqciSerializer

