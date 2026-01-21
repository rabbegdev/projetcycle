from rest_framework import serializers
from .models import Datavelo

class DataveloSerializer(serializers.ModelSerializer):
    class Meta:
        model = Datavelo
        fields = '__all__'