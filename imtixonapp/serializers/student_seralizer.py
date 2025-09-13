from rest_framework import serializers
from imtixonapp.models.studentsmodel import *

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Student
        fields=['name','surname','address','user']
