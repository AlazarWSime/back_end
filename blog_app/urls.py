from django.urls import path
from . import views
#from .views import update
urlpatterns =[
    
        path('update/', views.view_html, name='book_update'),

]