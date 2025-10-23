from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Student,Instructor,Course
from .serializer import InstructorSerializer,CourseSerializer,StudentSerializer,CourseWithIN_ST,StudentWithcourses

@api_view(["GET"])
def view_instructor(request):
    instructors = Instructor.objects.all()
    serializer = InstructorSerializer(instructors,many=True)
    return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
@api_view(["POST"])
def add_instructor(request):
    serializer = InstructorSerializer(data = request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED,)
    return Response( status=status.HTTP_400_BAD_REQUEST)
@api_view(["PUT"])
def update_instructoer(request,pk):
    instructor  = Instructor.objects.get(pk=pk)
    serializer = InstructorSerializer(instructor,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
    return Response( status=status.HTTP_304_NOT_MODIFIED)
@api_view(["DELETE"])
def delete_instructor(requset,pk):
   instructor = Instructor.objects.get(pk=pk)
   instructor.delete()
   return Response(status=status.HTTP_202_ACCEPTED)
@api_view(['GET'])
def students(requset):
    student = Student.objects.all()
    serializer = StudentSerializer(student,many= True)
    return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
@api_view(["POST"])
def add_student(request):
    serializer = StudentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response( status=status.HTTP_400_BAD_REQUEST)
@api_view(["PUT"])
def update_student(request,pk):
    student = Student.objects.get(pk=pk)
    serializer = StudentSerializer(student,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
    return Response( status=status.HTTP_304_NOT_MODIFIED)
@api_view(["DELETE"])
def delete_student(request,pk):
    student = Student.objects.get(pk=pk)
    student.delete()
    return Response(status=status.HTTP_202_ACCEPTED)
@api_view(["GET"])
def courses(request):
    course = Course.objects.all()
    serializer = CourseSerializer(course,many=True)
    return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
@api_view(["POST"])
def add_course(request):
    serializer = CourseSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(status=status.HTTP_400_BAD_REQUEST)
@api_view(["PUT"])
def update_course(request,pk):
    course = Course.objects.get(pk=pk)
    serializer = CourseSerializer(course,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
    return Response(status=status.HTTP_304_NOT_MODIFIED)
@api_view(["DELETE"])
def delete_course(request,pk):
    course = Course.objects.get(pk=pk)
    course.delete()
    return Response(status=status.HTTP_202_ACCEPTED)
@api_view(["GET"])
def co_in_st(request,pk):
    course = Course.objects.get(pk=pk)
    serializer  = CourseWithIN_ST(course)
    return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
@api_view(["GET"])
def studentwithcourses(request,pk):
    student = Student.objects.get(pk=pk)
    serializer = StudentWithcourses(student)
    return Response(serializer.data,status=status.HTTP_202_ACCEPTED)