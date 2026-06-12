import logging

from django.shortcuts import render, redirect
from django.contrib.auth import login,logout,authenticate

from .forms import RegisterForm


logger = logging.getLogger(__name__)


# function takes a request and returns a response
# the response in this case is the rendered template 'home.html'
def home(request):
    return render(request, 'core/home.html')

def login_page(request):
    return render(request, 'core/login.html')


def register_page(request):
    form = RegisterForm()
    return render(request, 'core/register.html', {'form': form})


def signup(request):
    if request.method != 'POST':
        return redirect('register-page')

    form = RegisterForm(request.POST) # request.POST is a dictionary-like object that contains all the data submitted in the form
    if form.is_valid(): 
        user = form.save() # form.save() saves the user to the database and returns the user object
        login(request, user) # login() is a function that takes a request and a user object and logs the user in by creating a session for them
        return redirect('home-page')

    logger.warning('Signup form errors: %s', form.errors.as_json())
    return render(request, 'core/register.html', {'form': form})
def logout_view(request):
    logout(request)
    return redirect('home-page')



def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home-page')
        else:
            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'login.html')