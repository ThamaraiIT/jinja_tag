from django.shortcuts import render

# Create your views here.


def htmlpage(request):
    d={'name':'Kannan','age':22}
    return render(request,'test.html',d)

