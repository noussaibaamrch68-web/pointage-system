from django.http import JsonResponse
from .models import Employes
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Employes
from .serializers import EmployeSerializer


@api_view(["GET"])
def employees_list(request):
    employees = Employes.objects.select_related("service").all()
    serializer = EmployeSerializer(employees, many=True)
    return Response(serializer.data)
