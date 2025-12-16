from rest_framework import serializers
from .models import Project

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        # Use fields that exist on `Project` model
        fields = ['id', 'title', 'description', 'image', 'url', 'date']
        read_only_fields = ('id',)