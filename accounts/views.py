from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import RegisterForm, CandidateForm
from .models import UserProfile, Candidate
from .utils import generate_summary, extract_skills
from django.contrib.auth.decorators import login_required
from .utils import generate_summary, extract_skills
from django.shortcuts import get_object_or_404


def register(request):
    form = RegisterForm()

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            role = form.cleaned_data['role']
            UserProfile.objects.create(user=user, role=role)

            # ✅ Redirect to login after register
            return redirect('login')

    return render(request, 'register.html', {'form': form})

# ✅ Login
def login_view(request):
    next_url = request.GET.get('next')

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)

            # 🔥 Redirect to original page
            if next_url:
                return redirect(next_url)
            
            profile = UserProfile.objects.get(user=user)
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

        if profile.role == 'candidate':
            return redirect('create')
        else:
            return redirect('dashboard')
        
    

    return render(request, 'login.html')

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')




@login_required
def create_profile(request):
    user = request.user

    # check if candidate already exists
    candidate = Candidate.objects.filter(user=user).first()

    if request.method == 'POST':
        form = CandidateForm(request.POST)

        if form.is_valid():
            data = form.cleaned_data

            # update user (name & email)
            user.username = data['name']
            user.email = data['email']
            user.save()

            if candidate:
                # update existing candidate
                candidate.skills = data['skills']
                candidate.experience = data['experience']
                candidate.projects = data['projects']
            else:
                # create new candidate
                candidate = form.save(commit=False)
                candidate.user = user

            # AI logic
            candidate.skills = extract_skills(candidate.skills)
            candidate.summary = generate_summary(
                candidate.skills,
                candidate.experience
            )

            candidate.save()
            return redirect('profile')

    else:
        # pre-fill form
        initial_data = {
            'name': user.username,
            'email': user.email
        }

        if candidate:
            initial_data.update({
                'skills': candidate.skills,
                'experience': candidate.experience,
                'projects': candidate.projects,
            })

        form = CandidateForm(initial=initial_data)

    return render(request, 'create_profile.html', {'form': form})

@login_required
def dashboard(request):
    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'recruiter':
        return redirect('create')  # prevent candidate

    candidates = Candidate.objects.all()
    return render(request, 'dashboard.html', {'candidates': candidates})

@login_required
def profile(request):
    candidate = Candidate.objects.get(user=request.user)
    return render(request, 'profile.html', {'candidate': candidate})

def home(request):
    return render(request, 'home.html')


@login_required
def candidate_detail(request, id):
    candidate = get_object_or_404(Candidate, id=id)
    return render(request, 'candidate_detail.html', {'candidate': candidate})
