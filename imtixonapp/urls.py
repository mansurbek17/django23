from django.urls import path, include
from rest_framework.routers import DefaultRouter
from imtixonapp.views.Crud_Teacher import TeacherView
from imtixonapp.views.Crud_Student import StudentView
from imtixonapp.views.User_Crud import UserView

router = DefaultRouter()
router.register(r'student', StudentView, basename='student')
router.register(r'teacher', TeacherView, basename='teacher')

urlpatterns = [
    path('', include(router.urls)),
    path('user/crud/', UserView.as_view(), name='user_crud'),
]
