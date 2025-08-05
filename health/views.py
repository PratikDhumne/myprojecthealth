from django.shortcuts import render, redirect
from .forms import HealthForm
from .models import HealthRecord
# Create your views here.


def submit_form(request):
    if request.method == 'POST':
        form = HealthForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'success.html')
    else:
        form = HealthForm()
    return render(request, 'form.html', {'form': form})

def view_records(request):
     records =HealthRecord.objects.all()
     return render(request, 'records.html', {'records': records})