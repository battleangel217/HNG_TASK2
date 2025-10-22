from rest_framework import serializers
from .models import *

class PropertiesSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertiesModel
        fields = '__all__'


class ValueSerializer(serializers.ModelSerializer):
    properties = PropertiesSerializer()
    class Meta:
        model = ValueModel
        fields = ("id", "value", "properties", "created_at")

    def create(self, validated_data):
        properties_data = validated_data.pop('properties')
        properties_instance = PropertiesModel.objects.create(**properties_data)
        value_instance = ValueModel.objects.create(properties=properties_instance, **validated_data)
        return value_instance