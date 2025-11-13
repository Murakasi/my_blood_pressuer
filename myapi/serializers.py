from rest_framework import serializers
from mysite.models import MyNote

class MyNoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = MyNote
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']