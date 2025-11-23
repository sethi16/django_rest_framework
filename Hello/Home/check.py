from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from .models import Student
from rest_framework import generics, status
from rest_framework.response import Response
from .serializers import StudentSerializer
from rest_framework.views import APIView
from rest_framework.decorators import api_view


#  manual way of serializeration
# Create your views here.
#def students(request):
#   student = {
#       "id":1,
#      "name":"Sarthak Sethi",
#     "age": 20
# }

#  alumini = Student.objects.all()
#  student_list = list(alumini.values())
# manual way of serializeration
#  return JsonResponse(student_list, safe=False)
# return HttpResponse("Hi, Django user, Let's try RestFramework")
# This is the way, I write JsonResponse with not json data!

@api_view(['GET', 'POST'])
def students(request):
    if request.method == "GET":
        students_qs = Student.objects.all()
        serializer = StudentSerializer(students_qs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == "POST":
       serializer =  StudentSerializer(data= request.data)
       if serializer.is_valid():
           serializer.save()
           return Response(serializer.data, status=status.HTTP_201_CREATED)
       #else:
      #    return Response(serializer.data, status = status.HTTP_404_NOT_FOUND)

    @api_view(['GET', 'POST'])
    def studentsdetailsview(request, pk):
        try:
            student = students.objects.all()
        except student.DoesNotExit:
            return Response(status=status.HTTP_404_NOT_FOUND)
        
        if request.method =="GET" :
            serializer =  StudentSerializer(student)
            return Response(serializer.data, status=status.HTTP_200_OK)

    
     
     
            
    
