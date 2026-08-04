from django.shortcuts import render, redirect
from .forms import NoteForm

def home(request):
    if request.method == "POST":
        form = NoteForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('home')

    else:
        form = NoteForm()

    return render(request, "home.html", {"form": form})