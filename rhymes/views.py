from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def rhyme(request, father,son):
    context={'father':father,'son':son}
    return render(request, 'rhyme1.html',context)