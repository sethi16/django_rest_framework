from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

# Create your views here.
   
def student(request):
    student = {
        "id" : 1,
        "name" : "Sarthak Sethi",
        "age" : 20
    }
    return JsonResponse(student)
