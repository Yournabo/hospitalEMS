from django.db import models

class Employee(models.Model):
    personnel_id_no = models.CharField(max_length=50, unique=True)
    surname = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, blank=True, null=True)
    day_of_birth = models.PositiveSmallIntegerField(blank=True, null=True)
    month_of_birth = models.PositiveSmallIntegerField(blank=True, null=True)
    year_of_birth = models.PositiveSmallIntegerField(blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    postal_code = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    gender = models.CharField(max_length=20, blank=True, null=True)
    marital_status = models.CharField(max_length=50, blank=True, null=True)
    mobile_phone = models.CharField(max_length=30, blank=True, null=True)
    home_phone = models.CharField(max_length=30, blank=True, null=True)

    def __str__(self):
        return f"{self.personnel_id_no} - {self.surname} {self.first_name}"

class PreviousEmployer(models.Model):
    employee = models.ForeignKey(Employee, related_name='previous_employers', on_delete=models.CASCADE)
    company_name = models.CharField(max_length=200)
    company_address = models.TextField(blank=True, null=True)
    company_phone = models.CharField(max_length=50, blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.company_name} ({self.employee.personnel_id_no})"

class NextOfKin(models.Model):
    employee = models.ForeignKey(Employee, related_name='next_of_kin', on_delete=models.CASCADE)
    first_name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    phone = models.CharField(max_length=50, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.surname} - {self.employee.personnel_id_no}"

class HolidayInfo(models.Model):
    employee = models.OneToOneField(Employee, related_name='holiday_info', on_delete=models.CASCADE)
    last_year_due_annual_leave_date = models.DateField(blank=True, null=True)  # LYDALD
    present_year_due_annual_leave_date = models.DateField(blank=True, null=True) # PYDALD
    number_of_days_permitted_per_year = models.PositiveSmallIntegerField(default=0) # NDPPY
    casual_leave_days_entitled = models.PositiveSmallIntegerField(default=0) # CLDE
    casual_leave_days_taken = models.PositiveSmallIntegerField(default=0)  # CLDT
    casual_leave_days_left = models.PositiveSmallIntegerField(default=0)  # CLDL

    def __str__(self):
        return f"HolidayInfo for {self.employee.personnel_id_no}"

class Qualification(models.Model):
    employee = models.ForeignKey(Employee, related_name='qualifications', on_delete=models.CASCADE)
    qualification = models.CharField(max_length=200)
    experience = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.qualification} - {self.employee.personnel_id_no}"

class SalaryInfo(models.Model):
    employee = models.OneToOneField(Employee, related_name='salary_info', on_delete=models.CASCADE)
    basic_salary = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    shift_allowance = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    call_duty_allowance = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    contract_addition = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    # deductions
    snr_union_dues = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    cont_pension_due = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    # allowances
    transport_allowance = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    housing_allowance = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    hazard_allowance = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    utility_allowance = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    meal_subsidy = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    omo_incentive = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    furniture_allowance = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return f"SalaryInfo for {self.employee.personnel_id_no}"


from django.utils import timezone

class LeaveRequest(models.Model):
    STATUS_CHOICES = [
        ('P', 'Pending'),
        ('A', 'Approved'),
        ('R', 'Rejected'),
    ]
    employee = models.ForeignKey(Employee, related_name='leave_requests', on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    reason = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=1, choices=STATUS_CHOICES, default='P')
    applied_on = models.DateTimeField(default=timezone.now)
    approved_on = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"Leave {self.id} - {self.get_status_display()} ({self.employee.personnel_id_no})"
