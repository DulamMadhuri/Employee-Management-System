from django.contrib import messages
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee
from .forms import EmployeeForm

def home(request):
    return render(request, "home.html", {"employee_count": Employee.objects.count()})

def add_employee(request):
    form = EmployeeForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Employee added successfully.")
        return redirect("employee_list")
    return render(request, "add_employee.html", {"form": form})

def employee_list(request):
    query = request.GET.get("q", "").strip()
    employees = Employee.objects.all()
    if query:
        employees = employees.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query) |
            Q(department__icontains=query)
        )
    return render(request, "employee_list.html", {"employees": employees, "query": query})

def edit_employee(request, id):
    employee = get_object_or_404(Employee, id=id)
    form = EmployeeForm(request.POST or None, instance=employee)
    if form.is_valid():
        form.save()
        messages.success(request, "Employee updated successfully.")
        return redirect("employee_list")
    return render(request, "edit_employee.html", {"form": form, "employee": employee})

def delete_employee(request, id):
    employee = get_object_or_404(Employee, id=id)
    if request.method == "POST":
        employee.delete()
        messages.success(request, "Employee deleted successfully.")
        return redirect("employee_list")
    return render(request, "confirm_delete.html", {"employee": employee})
