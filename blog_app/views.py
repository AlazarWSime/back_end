from django.shortcuts import render
from django.views.generic import UpdateView

from .models import Book
# Create your views here.
# class update(UpdateView):
#     model = Book 
#     fields = ['title','author' ]
#     template_name = 'update.html'
#     success_url = '/'

def view_html(request):
    return render(request, 'blog_app/update.html')


