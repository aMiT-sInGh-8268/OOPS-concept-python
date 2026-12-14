from rest_framework import serializers
from .models import StudentEntity

class StudentEntitySerializer(serializers.ModelSerializer):

    class Meta:
        model = StudentEntity
        fields = '__all__'  # fileds that need to seriaze , mentin here __all__ will ...
