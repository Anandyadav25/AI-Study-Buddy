from django.shortcuts import render
from .forms import NoteForm
from .ai_service import generate_summary
import fitz


def extract_text(pdf_path):
    text = ""

    doc = fitz.open(pdf_path)

    for page in doc:
        text += page.get_text()

    doc.close()

    return text


def home(request):

    summary = None

    if request.method == "POST":

        form = NoteForm(request.POST, request.FILES)

        if form.is_valid():

            note = form.save()

            pdf_path = note.pdf.path

            text = extract_text(pdf_path)

            summary = generate_summary(text)

            return render(
                request,
                "home.html",
                {
                    "form": form,
                    "summary": summary
                }
            )

    else:

        form = NoteForm()

    return render(
        request,
        "home.html",
        {
            "form": form,
            "summary": summary
        }
    )