from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def chat_room(request):
    context = {}
    return render(request,"index.html",context)