from django.shortcuts import render

def home(request):
    context = {
        'title': 'home',
        'features': ['Django', 'Templates', 'Static', 'Models', 'ORM', 'CRUD'],
    }
    return render(request, 'home.html', context)

def about(request):
    context = {
        'title': 'about',
        'features': ['Python', 'Django', 'DevOps'],
    }
    return render(request, 'about.html', context)

def hello(request, name):
    context = {'name': name}
    return render(request, 'hello.html', context)
