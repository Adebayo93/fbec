from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'index.html')

def single(request):
    return render(request, 'single.html')
