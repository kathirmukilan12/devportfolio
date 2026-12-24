from django.shortcuts import render, redirect
from .forms import RegisterForm


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            return redirect("login")

    else:
        form = RegisterForm()

    context = {
        "form": form,
    }

    return render(request, "accounts/register.html", context)