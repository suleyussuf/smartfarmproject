from django.shortcuts import render
from django.shortcuts import render, redirect, get_object_or_404
from .models import Livestock, Crop, Worker
from .forms import LivestockForm, CropForm, WorkerForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login,logout
from django.contrib.auth.forms import AuthenticationForm


@login_required
def index(request):
    context = {
        'livestock': Livestock.objects.count(),
        'crops': Crop.objects.count(),
        'workers': Worker.objects.count(),
    }
    return render(request, 'index.html', context)


@login_required
def livestock_list(request):
    items = Livestock.objects.all()
    return render(request, 'livestock_list.html', {'items': items})


@login_required
def add_livestock(request):
    form = LivestockForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('livestock_list')
    return render(request, 'form.html', {'form': form})


@login_required
def edit_livestock(request, pk):
    item = get_object_or_404(Livestock, pk=pk)
    form = LivestockForm(request.POST or None, instance=item)
    if form.is_valid():
        form.save()
        return redirect('livestock_list')
    return render(request, 'form.html', {'form': form})


@login_required
def delete_livestock(request, pk):
    item = get_object_or_404(Livestock, pk=pk)
    item.delete()
    return redirect('livestock_list')


# Authentication Views
def user_login(request):
    form = AuthenticationForm(request, data=request.POST or None)
    if form.is_valid():
        user = form.get_user()
        login(request, user)
        return redirect('index')
    return render(request, 'login.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('login')


# crops views
def crop_list(request):
    crops = Crop.objects.all()
    return render(request, 'crop_list.html', {'crops': crops})


def add_crop(request):
    form = CropForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('crop_list')
    return render(request, 'form.html', {'form': form})


def edit_crop(request, pk):
    crop = get_object_or_404(Crop, pk=pk)
    form = CropForm(request.POST or None, instance=crop)
    if form.is_valid():
        form.save()
        return redirect('crop_list')
    return render(request, 'form.html', {'form': form})


def delete_crop(request, pk):
    crop = get_object_or_404(Crop, pk=pk)
    crop.delete()
    return redirect('crop_list')



# WORKERS
def worker_list(request):
    workers = Worker.objects.all()
    return render(request, 'worker_list.html', {'workers': workers})


def add_worker(request):
    form = WorkerForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('worker_list')
    return render(request, 'form.html', {'form': form})


def edit_worker(request, pk):
    worker = get_object_or_404(Worker, pk=pk)
    form = WorkerForm(request.POST or None, instance=worker)
    if form.is_valid():
        form.save()
        return redirect('worker_list')
    return render(request, 'form.html', {'form': form})


def delete_worker(request, pk):
    worker = get_object_or_404(Worker, pk=pk)
    worker.delete()
    return redirect('worker_list')
