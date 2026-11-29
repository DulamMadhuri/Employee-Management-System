from django.contrib import admin
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "phone", "department", "salary", "joining_date")
    search_fields = ("name", "email", "department")
    list_filter = ("department",)
