from Home.serializers import StudentSerializer, employeeSerializer
from rest_framework import status, mixins, generics
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.decorators import api_view
from employee.models import employees
from django.http import Http404
from .models import Student
from blogs.models import blog, comments
from blogs.serializers import blogSerializers, commentsSerializers


# ---------------------------------------------------------
# STUDENTS LIST + CREATE + DELETE ALL
# ---------------------------------------------------------
@api_view(['GET', 'POST', 'DELETE'])
def students(request):
    if request.method == "GET":
        student1 = Student.objects.all()
        serializer = StudentSerializer(student1, many=True)
        return Response(serializer.data)

    elif request.method == "POST":
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        Student.objects.all().delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ---------------------------------------------------------
# SINGLE STUDENT GET, PUT, DELETE
# ---------------------------------------------------------
@api_view(['GET', 'PUT', 'DELETE'])
def studentsdetailsview(request, pk):
    try:
        student2 = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        serializer = StudentSerializer(student2)
        return Response(serializer.data)

    elif request.method == "PUT":
        serializer = StudentSerializer(student2, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        student2.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ---------------------------------------------------------
# EMPLOYEE LIST + CREATE + DELETE ALL
# ---------------------------------------------------------
"""""
class all(APIView):
    def get(self, request):
        emp = employees.objects.all()
        serializer = employeeSerializer(emp, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = employeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request):
        employees.objects.all().delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    """""


# ---------------------------------------------------------
# SINGLE EMPLOYEE GET, PUT, DELETE
# ---------------------------------------------------------
# take care of identation here

# this is used for long line comments
"""""
class allemployee(APIView):
    def get_object(self, pk):
        try:
            return employees.objects.get(pk=pk)
        except employees.DoesNotExist:
            raise Http404

    def get(self, request, pk):
        emp = self.get_object(pk)
        serializer = employeeSerializer(emp)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        emp = self.get_object(pk)
        serializer = employeeSerializer(emp, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        emp = self.get_object(pk)
        emp.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
"""""
# List & Create is only for all, not for PK
"""
class all(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = employees.objects.all()
    serializer_class = employeeSerializer

    def get(self, request):
        return self.list(request)
    
    def post(self, request):
        return self.create(request)
    
class allemployee(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
        queryset = employees.objects.all()
        serializer_class = employeeSerializer

        def get(self, request, pk):
            return self.retrieve(request, pk)
        
        def put(self, request, pk):
            return self.update(request,pk)
        
        def delete(self, request, pk):
            return self.destroy(request,pk)

"""
# queryset, queryset are the main parts of generics, have to be used

class all(generics.ListCreateAPIView):
    queryset = employees.objects.all()
    serializer_class = employeeSerializer

class allemployee(generics.RetrieveUpdateDestroyAPIView):
    queryset = employees.objects.all()
    serializer_class = employeeSerializer
    lookup_field = "pk"

  # ---
  # BlogView

class blogview(generics.ListCreateAPIView):
    queryset = blog.objects.all()
    serializer_class = blogSerializers

class blogview1(generics.RetrieveUpdateDestroyAPIView):
    queryset = blog.objects.all()
    serializer_class = blogSerializers
    lookup_field ="pk"

class commentsview(generics.ListCreateAPIView):
    queryset = comments.objects.all()
    serializer_class = commentsSerializers
    


class commentsview1(generics.RetrieveUpdateDestroyAPIView):
    queryset = comments.objects.all()
    serializer_class = commentsSerializers
    lookup_field ="pk"
