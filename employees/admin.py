from django.contrib import admin
from .models import Employee, PreviousEmployer, NextOfKin, HolidayInfo, Qualification, SalaryInfo
admin.site.site_header = 'HOSPITAL EMS'
@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('personnel_id_no', 'surname', 'first_name', 'mobile_phone')
    search_fields = ('personnel_id_no', 'surname', 'first_name')

admin.site.register(PreviousEmployer)
admin.site.register(NextOfKin)
admin.site.register(HolidayInfo)
admin.site.register(Qualification)
admin.site.register(SalaryInfo)


from .models import LeaveRequest

@admin.register(LeaveRequest)
class LeaveRequestAdmin(admin.ModelAdmin):
    list_display = ('employee', 'start_date', 'end_date', 'status', 'applied_on', 'approved_on')
    list_filter = ('status',)
    search_fields = ('employee__personnel_id_no', 'employee__surname', 'employee__first_name')
