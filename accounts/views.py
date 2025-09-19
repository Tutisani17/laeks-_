from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .forms import RegistrationForm

def register_view(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            return render(request, 'accounts/register_result.html', {'data': data})
    else:
        form = RegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})