from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User, Group
from django.contrib.auth.decorators import login_required, permission_required
from .forms import PostForm, RegisterForm
from .models import Post

from django.contrib import messages

@login_required
def home(request):
    if request.method == 'POST':
        user_id = request.POST.get('user_id')
        post_id = request.POST.get('post_id')

        # banir usuário (remover dos grupos)
        if user_id and request.user.is_staff:
            try:
                user_to_ban = User.objects.get(id=user_id)
                groups = Group.objects.filter(name__in=['default', 'mod'])
                for group in groups:
                    group.user_set.remove(user_to_ban)
                
                messages.success(request, f"User {user_to_ban.username} removed from groups!")
                return redirect('home')
            except User.DoesNotExist:
                messages.error(request, "User not found.")

        # deletar post
        if post_id:
            try:
                if request.user.has_perm('main.delete_post'):
                    post = Post.objects.get(id=post_id)
                else:
                    post = Post.objects.get(id=post_id, author=request.user)
                
                post.delete()
                messages.success(request, "Post deleted successfully!")
                return redirect('home')
            except Post.DoesNotExist:
                messages.error(request, "Post not found or permission denied.")

    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'main/home.html', {'posts': posts})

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
@permission_required('main.add_post', raise_exception=True)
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