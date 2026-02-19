from django.shortcuts import render

def home(request):
    return render(request, 'index.html')


def department(request, dept_name):
    return render(request, 'department.html', {
        'department': dept_name.upper()
    })
