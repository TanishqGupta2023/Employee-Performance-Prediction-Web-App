from .models import Employee

def employee_dropdown(request):
    employees = Employee.objects.all()
    return {'employees': employees}
