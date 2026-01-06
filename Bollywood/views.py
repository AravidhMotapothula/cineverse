from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def sharuk(request):
    return render(request, 'srk.html')

def sushant(request):
    return render(request,'ssr.html')

