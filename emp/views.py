from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee
from .forms import EmployeeForm
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.urls import reverse
from django.db.models import Count
import joblib
import pandas as pd
from django.shortcuts import render
from .forms import PredictionForm

from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from .forms import PredictionForm
@login_required
def home(request):
    employees = Employee.objects.all()
    return render(request, 'employee_app/home.html', {'employees': employees})
def h1(request):
    if request.user.is_authenticated:
        return redirect('home')  
    return render(request, 'employee_app/h1.html')

def dashboard(request):
    dept_data = (
        Employee.objects.values('department')
        .annotate(count=Count('id'))
        .order_by('department')
    )
    
    departments = [entry['department'] for entry in dept_data]
    counts = [entry['count'] for entry in dept_data]

    return render(request, 'employee_app/dashboard.html', {
        'departments': departments,
        'counts': counts
    })
def user_login(request):
    if request.method == "POST":
        uname = request.POST['username']
        pwd = request.POST['password']
        user = authenticate(username=uname, password=pwd)
        if user:
            login(request, user)
            messages.success(request,"Logged in Sucessfully")
            return redirect('home')
        else:
            messages.error(request, "Invalid credentials")
    return render(request, 'employee_app/login.html')



def user_logout(request):
    logout(request)
    messages.success(request, "Logged out successfully!")
    return redirect('login')
def user_register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if not username or not email or not password:
            messages.error(request, 'All fields are required.')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken')
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered')
            return redirect('register')

        try:
            validate_password(password)
            user = User.objects.create_user(username=username, email=email, password=password)
            user.save()
            
            return redirect('login')
        except ValidationError as e:
            for error in e:
                messages.error(request, error)
            return redirect('register')

    return render(request, 'employee_app/register.html')


@login_required
def add_employee(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Employee data added successfully")
            return redirect('home')
        else:
            messages.error(request, "Error in adding employee data")
    else:
        form = EmployeeForm()
    return render(request, 'employee_app/add_employee.html', {'form': form}) 
    

@login_required
def update_employee(request, id):
    employee = get_object_or_404(Employee, id=id)
    
    if request.method == "POST":
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            if form.has_changed():
                form.save()
                messages.success(request, "Employee updated successfully!")  
                return redirect('home')  
            else:
                messages.error(request, "No changes detected. Please edit some fields before saving.")
        else:
            messages.error(request, "Employee not updated. Please correct the errors below.")
    else:
        form = EmployeeForm(instance=employee)

    return render(request, 'employee_app/update_employee.html', {'form': form, 'employee': employee})

@login_required
def delete_employee(request, id):
    employee = get_object_or_404(Employee, id=id)
    employee.delete()
    messages.success(request, "Employee deleted successfully.")
    return redirect('home')

def select_department(request):
    selected_dept = request.GET.get('department')
    employees = Employee.objects.filter(department=selected_dept) if selected_dept else []

    return render(request, 'employee_app/select_department.html', {
        'selected_dept': selected_dept,
        'employees': employees
    })
import joblib
import pandas as pd
from django.shortcuts import render
from .forms import PredictionForm

def predict_performance(request):
    prediction = None
    label = None

    if request.method == 'POST':
        form = PredictionForm(request.POST)
        if form.is_valid():
            try:
             
                model = joblib.load('employee_performance_model_v2.pkl')
                label_encoders = joblib.load('label_encoders_v2.pkl')

             
                data = {
                    'Age': int(form.cleaned_data['age']),
                    'Gender': form.cleaned_data['gender'],
                    'Department': form.cleaned_data['department'],
                    'EducationLevel': form.cleaned_data['education_level'],
                    'YearsAtCompany': int(form.cleaned_data['years_at_company']),
                    'NumProjects': int(form.cleaned_data['num_projects']),
                    'MonthlyIncome': int(form.cleaned_data['monthly_income']),
                    'TrainingHours': int(form.cleaned_data['training_hours']),
                    'AbsenteeismDays': int(form.cleaned_data['absenteeism_days']),
                    'SatisfactionScore': float(form.cleaned_data['satisfaction_score']),
                }

                for col in ['Gender', 'Department', 'EducationLevel']:
                    le = label_encoders[col]
                    data[col] = le.transform([data[col]])[0]

                df = pd.DataFrame([data])

                prediction = model.predict(df)[0]

                label = label_encoders['PerformanceRating'].inverse_transform([prediction])[0]

            except Exception as e:
                form.add_error(None, f"Error: {str(e)}")

    else:
        form = PredictionForm()

    return render(request, 'employee_app/predict.html', {
        'form': form,
        'prediction': prediction,
        'label': label
    })
