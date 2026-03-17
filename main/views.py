from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .forms import PostForm, RegisterForm
from .models import Post

@login_required
def home(request):
    
    if request.method == 'POST' and 'post_id' in request.POST:
        post_id = request.POST.get('post_id')
        try:
            post = Post.objects.get(id=post_id, author=request.user)
            post.delete()
            return redirect('home')
        except Post.DoesNotExist:
            pass  # Optionally handle the case where the post does not exist or does not belong to the user
    
    return render(request, 'main/home.html', {'posts': Post.objects.all().order_by('-created_at')})

def sign_up(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'registration/sign_up.html', {'form': form})

@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('home')
    else:
        form = PostForm()
    return render(request, 'main/create_post.html', {'form': form})