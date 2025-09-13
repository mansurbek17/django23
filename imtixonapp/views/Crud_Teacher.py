from rest_framework.viewsets import ModelViewSet
from imtixonapp.models import Teacher
from imtixonapp.serializers.teacher_seralizer import *

class TeacherView(ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = FTeacherSerializer


