from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.dashboard, name='employees-dashboard'),
    path('list/', views.employees_list, name='employees-list'),
    path('<int:pk>/', views.employee_detail, name='employees-detail'),
    path('salary/<int:pk>/', views.my_salary, name='my-salary'),
    path('salaries/', views.salary_list, name='salary-list'),
    path('leaves/', views.leave_list, name='leave-list'),
    path('leaves/new/', views.leave_request_create, name='leave-request-create'),
    path('accounts/login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
]
