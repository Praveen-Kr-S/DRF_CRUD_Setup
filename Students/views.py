from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
import rest_framework.status as status
from .models import Student
from .serializers import StudentSerializers
from rest_framework.permissions import IsAuthenticated

class AllStudents(APIView):
    permission_classes = [IsAuthenticated]
    #set of variables and functions
    def get(self,request):
        allstudents = Student.objects.all()
        serializer = StudentSerializers(allstudents,many=True)
        # return Response(data={"message":"Hello Developers"},status=status.HTTP_200_OK)
        return Response(serializer.data,status=status.HTTP_200_OK)

class AddStudent(APIView):
    permission_classes = [IsAuthenticated]
    def post(self,request):
        studentserializer = StudentSerializers(data=request.data)
        if studentserializer.is_valid():
            studentserializer.save()
            return Response(studentserializer.data,status=status.HTTP_201_CREATED)
        return Response(studentserializer.errors,status=status.HTTP_400_BAD_REQUEST)

class EditStudent(APIView):
    permission_classes = [IsAuthenticated]
    def put(self,request,id):
        try:
            student = Student.objects.get(id=id)
        except Student.DoesNotExist:
            return Response({"error":"student not found"},status=status.HTTP_404_NOT_FOUND)

        serializer = StudentSerializers(student,request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class DeleteStudent(APIView):
    permission_classes = [IsAuthenticated]
    def delete(self,request,id):
        try:
            student = Student.objects.get(id=id)
        except Student.DoesNotExist:
            return Response({"error":"student not found"},status=status.HTTP_404_NOT_FOUND)

        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


        