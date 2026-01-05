from django.contrib import admin
from django.urls import path
from emp import views
from django.contrib.auth import views as auth_views
from django.contrib.auth.views import LogoutView
urlpatterns = [
    path('', views.h1, name='landing_page'),  # This is public homepage
    path('home/', views.home, name='home'),
    path("admin/", admin.site.urls),
    path('add/', views.add_employee, name='add_employee'),
    path('update/<int:id>/', views.update_employee, name='update_employee'),
    path('delete/<int:id>/', views.delete_employee, name='delete_employee'),
    path('login/', auth_views.LoginView.as_view(template_name='employee_app/login.html'), name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('register/', views.user_register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('select-department/', views.select_department, name='select_department'),
    path('password_reset/', auth_views.PasswordResetView.as_view(
        template_name='employee_app/password_reset_form.html'
    ), name='password_reset'),
    path('predict/', views.predict_performance, name='predict_performance'),
]
