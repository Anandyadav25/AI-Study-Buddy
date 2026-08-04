import fitz
from django.shortcuts import render

from .forms import NoteForm
from .ai_service import generate_study_material


def extract_text(pdf_path):

    text = ""

    doc = fitz.open(pdf_path)

    for page in doc:
        text += page.get_text()

    doc.close()

    return text


def home(request):

    result = None

    if request.method == "POST":

        form = NoteForm(request.POST, request.FILES)

        if form.is_valid():

            note = form.save()

            pdf_path = note.pdf.path

            text = extract_text(pdf_path)

            result = generate_study_material(text)

    else:

        form = NoteForm()

    return render(request,"home.html",{

        "form":form,

        "result":result

    })