from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Employee, SalaryInfo, LeaveRequest
from .forms import LeaveRequestForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Employee,  LeaveRequest
from django.contrib import messages

def dashboard(request):
    employee_count = Employee.objects.count()
    pending_leaves = LeaveRequest.objects.filter(status='P').count()
    return render(request, 'dashboard.html', {'employee_count': employee_count, 'pending_leaves': pending_leaves})

def employees_list(request):
    employees = Employee.objects.all()
    return render(request, 'employees_list.html', {'employees': employees})

def employee_detail(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    return render(request, 'employee_detail.html', {'employee': employee})

@login_required
def my_salary(request, pk):
    try:
        salary = get_object_or_404(SalaryInfo, pk=pk)
    except Exception:
        # try to find by personnel id matching username as fallback in sample data
        salary = None
    return render(request, 'salary_detail.html', {'salary': salary})

@login_required
def salary_list(request):
    # Get all salary records from the database
    salaries = SalaryInfo.objects.select_related('employee').all() 

    # Pass the list to the template
    return render(request, 'salary_list.html', {'salaries': salaries})

@login_required
def leave_list(request):
    if request.user.is_staff:
        # admin sees all leave requests
        leaves = LeaveRequest.objects.all().order_by('-applied_on')
    else:
        # employee sees their leaves
        try:
            leaves = request.user.employee.leave_requests.all().order_by('-applied_on')
        except Exception:
            leaves = LeaveRequest.objects.none()
    return render(request, 'leave_list.html', {'leaves': leaves})

@login_required
def leave_request_create(request):
    if request.method == 'POST':
        form = LeaveRequestForm(request.POST)
        if form.is_valid():
            leave = form.save(commit=False)
            # associate employee: try via user->employee relation, else first employee
            try:
                leave.employee = request.user.employee
            except Exception:
                leave.employee = Employee.objects.first()
            leave.save()
            return redirect('leave-list')
    else:
        form = LeaveRequestForm()
    return render(request, 'leave_request_form.html', {'form': form})



@login_required
def employee_dashboard(request):
    employee = Employee.objects.get(user=request.user)
    salary = SalaryInfo.objects.filter(employee=employee).first()
    leaves = LeaveRequest.objects.filter(employee=employee).order_by('-start_date')[:5]  # last 5 leaves

    # Handle leave form submission
    if request.method == 'POST':
        form = LeaveRequestForm(request.POST)
        if form.is_valid():
            leave = form.save(commit=False)
            leave.employee = employee
            leave.status = 'Pending'
            leave.save()
            messages.success(request, "Leave request submitted successfully!")
            return redirect('employee_dashboard')
    else:
        form = LeaveRequestForm()

    context = {
        'employee': employee,
        'salary': salary,
        'leaves': leaves,
        'form': form,
    }
    return render(request, 'employees/employee_dashboard.html', context)

