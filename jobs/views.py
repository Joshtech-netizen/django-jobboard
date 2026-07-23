from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Welcome to the Job Board!</h1>")

def categories(request):
    return HttpResponse("<h1>Job Categories</h1>")

def job_detail(request):
    return HttpResponse("<h1>Job Detail Page</h1>")