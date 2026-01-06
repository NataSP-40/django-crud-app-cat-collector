from django.shortcuts import render

# Create your views here.

# Import HttpResponse to send text-based responses
from django.http import HttpResponse
from .models import Cat

# Define the home view function
def home(request):
    # Send a simple HTML response
    return render(request, 'home.html')

# define a new function named about. This function should return an HTTP response that includes the text <h1>About the CatCollector</h1>. Make sure to import HttpResponse from django.http if it’s not already imported.
# def about(request):
#     return HttpResponse('<h1>About the CatCollector</h1>')
def about(request):
    return render(request, 'about.html')

def cat_index(request): # must be the same as in urls.py line 8
    cats = Cat.objects.all() # Retrieve all Cat instances from the database
    # Render the cats/index.html template with the cats data
    return render(request, 'cats/index.html', {'cats': cats}) # to render the cats data that is above


def cat_detail(request, cat_id): # must match the parameter in urls.py line 9
    cat = Cat.objects.get(id=cat_id) # Retrieve the Cat instance with the given cat_id
    return render(request, 'cats/detail.html', {'cat': cat}) # Render the cats/detail.html template with the cat data