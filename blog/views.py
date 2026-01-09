from django.shortcuts import render, redirect,  get_object_or_404
from .models import Post
from django import forms
from django.urls import reverse
from .models import Post, Profile
from django.core.paginator import Paginator
from .forms import ContactForm, RegisterForm, PostForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.utils.text import slugify
from django.contrib.auth.models import User
from django.db.models import Q
import logging


logger = logging.getLogger("TESTING")


# Create your views here.
def home(request):
    all_posts = Post.objects.all().order_by('-created')  # newest first
    paginated_posts = Paginator(all_posts, 5)
    page_number = request.GET.get('page');
    page_to_display = paginated_posts.get_page(page_number)
     # Fetch profiles of all users in the posts
    user_ids = [post.user.id for post in page_to_display]
    profiles = Profile.objects.filter(user__id__in=user_ids)

    # Build a mapping: user.id -> profile
    profile_dict = {profile.user.id: profile for profile in profiles}

    return render(request, 'home.html', {
        'page_to_display': page_to_display,
        'profile_dict': profile_dict,
    })

#User Signup page
def signUp(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            profile_pic = form.cleaned_data.get('profile_pic')
            # Create profile manually (no signal)
            Profile.objects.create(user=user, profile_pic=profile_pic)
            login(request, user)   
            return redirect('blog:homepage') 
    else:
        form = RegisterForm()
    return render(request, 'registration/sign-up.html', { 'form' : form })

        
@login_required
def user_description(request):
    user = request.user
    try:
        profile = Profile.objects.get(user=user)
    except Profile.DoesNotExist:
        profile = None  # fallback if no profile exists

    posts = Post.objects.filter(user=user)
    paginated_posts = Paginator(posts, 5)
    page_number = request.GET.get('page');
    page_to_display = paginated_posts.get_page(page_number)

    return render(request, 'user_description.html', {
        'profile_user': user,
        'profile': profile,
        'posts': posts,
        'page_to_display' : page_to_display,
    })


def logout_view(request):
    logout(request)
    return redirect('blog:homepage') 

# View for creating a new blog post
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)  # Filled with submitted data
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.slug = slugify(post.title)
            post.save()
            return redirect(reverse("blog:homepage"))  # Go to homepage after saving
    else:
        form = PostForm()  # Empty form shown in browser
    return render(request, 'create_form.html', {'form': form})

def contactView(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        if form.is_valid():
            logger.debug(f"name : {form.cleaned_data['name']} \n email : {form.cleaned_data['email']} \n message : {form.cleaned_data['message']}")
        else:
            logger.debug("Error in Form Submission")
            return render(request, 'contact.html', {'form' : form, 'name' : name, 'email' : email, 'message' : message})
    return render(request, 'contact.html')

def detail(request, slug):
    post = Post.objects.get(slug = slug)
    return render(request, 'detail.html', {'post' : post})

def user_profile_view(request, username):
    user = get_object_or_404(User, username=username)
    posts = Post.objects.filter(user=user).order_by('-created')
    paginated_posts = Paginator(posts, 5)
    page_number = request.GET.get('page');
    page_to_display = paginated_posts.get_page(page_number)
    return render(request, "user_shower.html", {"profile_user": user, "posts": posts, "page_to_display" : page_to_display})

@login_required
def edit_post(request, slug):
    post = get_object_or_404(Post, slug=slug)

    # Ensure only the owner can edit
    if post.user != request.user:
        return redirect('/')  # or raise 403 Forbidden

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect('/')  # or redirect to the post's detail page
    else:
        form = PostForm(instance=post)

    return render(request, 'edit_post.html', {'form': form, 'post': post})


from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Post

@login_required
def delete_post(request, slug):
    post = get_object_or_404(Post, slug=slug)

    # Only allow the author to delete
    if request.user != post.user:
        return redirect('/')  # or show a 403 page

    if request.method == 'POST':
        post.delete()
        return redirect('/')

    return redirect('/me')

from django.db.models import Q

from django.db.models import Q
from django.core.paginator import Paginator
from django.shortcuts import render
from .models import Post

def search_posts(request):
    query = request.GET.get('q')
    results = []

    if query:
        results = Post.objects.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query) |
            Q(user__username__icontains=query)
        ).order_by("-created")

    # Optional: Add pagination (e.g., 5 posts per page)
    paginator = Paginator(results, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'query': query,
        'results': page_obj
    }
    return render(request, 'search_results.html', context)











