from django.shortcuts import render
from accounts.models import Candidate

def dashboard(request):
    candidates = Candidate.objects.all()
    return render(request, 'dashboard.html', {'candidates': candidates})

def candidate_detail(request, id):
    candidate = Candidate.objects.get(id=id)
    return render(request, 'candidate_detail.html', {'candidate': candidate})
