from django.shortcuts import render
from django.shortcuts import redirect
from .forms import EmployeeForm
from .models import Employee

# Create view
def create_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list')
    else:
        form = EmployeeForm() 
    return render(request, 'create.html', {'form':form})

# list view
def employee_list(request):
    employee = Employee.objects.all()
    return render(request, 'list.html', {'employees':employee})