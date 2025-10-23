from rest_framework import serializers
from .models import Instructor,Student,Course
class InstructorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Instructor
        fields = "__all__"
class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = [
            "title",
            "description"
        ]
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = "__all__" 
class CourseWithIN_ST(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = "__all__"
class StudentWithcourses(serializers.ModelSerializer):
    student_course = CourseSerializer(many=True,read_only=True)
    class Meta:
        model = Student
        fields = "__all__"