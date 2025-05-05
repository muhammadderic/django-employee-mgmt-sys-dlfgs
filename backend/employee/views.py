from django.http import HttpResponse
from django.shortcuts import render
from django.shortcuts import redirect
from .forms import EmployeeForm

def home(request):
    return HttpResponse("This is the list of employees!")

# Create view
def create_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = EmployeeForm() 
    return render(request, 'create.html', {'form':form})