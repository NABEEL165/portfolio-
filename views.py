from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request,'index.html')


from django.shortcuts import render, redirect
# from .models import Contact

# Handle form submission
from django.shortcuts import render, redirect
from .forms import ContactForm
from .models import Contact

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        # Save into database
        Contact.objects.create(name=name, email=email, message=message)
        return redirect("/")  # Redirect after submit

    return render(request, "contact.html")  # Your form page


# Show submitted contacts
def contactlist(request):
    contacts = Contact.objects.all().order_by("-created_at")  # Latest first
    return render(request, "contactlist.html", {"contacts": contacts})
