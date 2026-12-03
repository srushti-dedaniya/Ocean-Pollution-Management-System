from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import SurveyResponse, Resource # Import Resource
from django.db import IntegrityError

# --- Authentication (Researchers) ---
# Your signup/login logic is already storing researchers in the DB automatically!

def signup_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        pass1 = request.POST['password']
        pass2 = request.POST['confirm_password']

        if pass1 != pass2:
            messages.error(request, "Passwords do not match")
            return redirect('signup')

        try:
            # Check if username exists (Case-insensitive check is safer)
            if User.objects.filter(username__iexact=username).exists():
                messages.error(request, "Username already taken! Choose another.")
                return redirect('signup')

            # Create the user
            User.objects.create_user(username, email, pass1)
            messages.success(request, "Researcher registered! Please Login.")
            return redirect('login')

        except IntegrityError:
            # This catches the crash if the database rejects the username
            messages.error(request, "Username already taken! Choose another.")
            return redirect('signup')

    return render(request, 'signup.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        pass1 = request.POST['password']
        user = authenticate(request, username=username, password=pass1)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid Credentials")
            
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('home')

# --- Public Pages ---

def home_view(request):
    return render(request, 'home.html')

def awareness_view(request):
    return render(request, 'awareness.html')

def dashboard_view(request):
    return render(request, 'dashboard.html')

def survey_view(request):
    if request.method == 'POST':
        user_instance = request.user if request.user.is_authenticated else None
        
        SurveyResponse.objects.create(
            user=user_instance,
            question_1=request.POST.get('q1'),
            question_2=request.POST.get('q2'),
            question_3=request.POST.get('q3'),
            question_4=request.POST.get('q4'),
            question_5=request.POST.get('q5'),
            question_6=request.POST.get('q6'),
            question_7=request.POST.get('q7'),
            question_8=request.POST.get('q8'),
            question_9=request.POST.get('q9'),
            question_10=request.POST.get('q10')
        )
        messages.success(request, "Feedback submitted successfully!")
        return redirect('dashboard')
        
    return render(request, 'survey.html')

# --- Resources Logic (New) ---

import os  # <--- Add this at the very top of views.py

# ... (Keep all other views like home, login, survey exactly the same) ...

def resources_view(request):
    # logic for ADDING a resource (Researcher only)
    if request.method == 'POST' and request.user.is_authenticated:
        title = request.POST.get('title')
        desc = request.POST.get('description')
        link = request.POST.get('external_link')
        uploaded_file = request.FILES.get('pdf_file')

        # Variables to hold file info
        fname = ""
        ftype = ""

        # Logic: If a file is uploaded, get its real name and type
        if uploaded_file:
            fname = uploaded_file.name  # e.g., "my_project.pdf"
            # Extract "pdf" from the name and make it "PDF"
            ftype = os.path.splitext(fname)[1].replace('.', '').upper()

        # Save everything to Database
        Resource.objects.create(
            title=title,
            description=desc,
            external_link=link,
            pdf_file=uploaded_file,
            file_name=fname,   # <--- Saving Name
            file_type=ftype,   # <--- Saving Type
            uploaded_by=request.user
        )
        messages.success(request, "Resource published successfully!")
        return redirect('resources')

    # Logic for DISPLAYING resources (Keep as is)
    all_resources = Resource.objects.all().order_by('-uploaded_at')
    return render(request, 'resources.html', {'resources': all_resources})