from rest_framework import serializers
from .models import *
from datetime import timedelta

class QoshiqciSerializer(serializers.ModelSerializer):
    class Meta:
        model = Qoshiqchi
        fields = '__all__'

class AlbomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Albom
        fields = '__all__'

class QoshiqSerializer(serializers.ModelSerializer):
    class Meta:
        model = Qoshiq
        fields = '__all__'

    def validate_fayl(self,fayl):
        if fayl and not fayl.name.endswith('.mp3'):
            raise serializers.ValidationError(
                "Faqat .mp3 fayl yuklash mumkin!"
            )
        return fayl

    def validate_davomiylik(self,davomiylik):
        if davomiylik > timedelta(minutes=7):
            raise serializers.ValidationError(
                "Qo'shiq 7 daqiqadan ko'p bo'lmasligi kerak!"
            )
        return davomiylik
    class Meta:
        model = Qoshiq
        fields = '__all__'