from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Car
from .forms import CarForm



def home(request):
    total_cars = Car.objects.count()
    return render(request, 'inventory/home.html', {'total_cars': total_cars})



@login_required
def car_list(request):
    query = request.GET.get('q', '')         
    cars = Car.objects.all()

    if query:
        cars = cars.filter(brand__icontains=query) | cars.filter(model__icontains=query)

    paginator = Paginator(cars, 5)            
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'inventory/car_list.html', {
        'page_obj': page_obj,
        'query': query,
    })


@login_required
def car_create(request):
    if request.method == 'POST':
        form = CarForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Voiture ajoutée avec succès !')
            return redirect('car_list') #To send me back to the cars list page
    else:
        form = CarForm()
    return render(request, 'inventory/car_form.html', {'form': form, 'title': 'Ajouter une voiture'})


@login_required
def car_update(request, pk): #using the ID to update rthe car
    car = get_object_or_404(Car, pk=pk)
    if request.method == 'POST':
        form = CarForm(request.POST, instance=car)
        if form.is_valid():
            form.save()
            messages.success(request, 'Voiture modifiée avec succès !')
            return redirect('car_list')
    else:
        form = CarForm(instance=car)
    return render(request, 'inventory/car_form.html', {'form': form, 'title': 'Modifier la voiture'})


@login_required
def car_delete(request, pk):
    car = get_object_or_404(Car, pk=pk)
    if request.method == 'POST':
        car.delete()
        messages.success(request, 'Voiture supprimée.')
        return redirect('car_list')
    return render(request, 'inventory/car_confirm_delete.html', {'car': car})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('car_list')
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('car_list')
        else:
            messages.error(request, 'Identifiants incorrects.')
    else:
        form = AuthenticationForm()
    return render(request, 'inventory/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')
