from .forms import PostForm, ContactForm
from django.shortcuts import render, get_object_or_404, redirect
from .models import Post
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import authenticate, login, logout
from django.core.paginator import Paginator
from django.contrib import messages

# Create your views here.
def home(request):
    query = request.GET.get('search', '')  # Get the search query from the URL, default to an empty string
    if query:
        blogs = Post.objects.filter(title__icontains=query).order_by('-created_at')  # Search only in titles
    else:
        blogs = Post.objects.all().order_by('-created_at')

    paginator = Paginator(blogs, 2)
    page_number = request.GET.get('page')
    ap = paginator.get_page(page_number)

    return render(request, 'myapp/home.html', {'ap': ap, 'query': query})

def about(request):
    return render(request, 'myapp/about.html')

def contact(request):
    form = ContactForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Data inserted successfully")
    return render(request, 'myapp/contact.html', {'form': form})

def register(request):
    if request.method == 'POST':
        f = UserCreationForm(request.POST)
        if f.is_valid():
            f.save()
            return redirect('thank_you')
    else:
        f = UserCreationForm()
    return render(request, 'myapp/register.html', {'f': f})

def user_logout(request):
    logout(request)
    return redirect('login')

def thank_you(request):
    return render(request, 'myapp/thank_you.html')

def dashboard(request):
    blogs = Post.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'myapp/dashboard.html', {'blogs': blogs})

def createpost(request):
    if request.method == 'POST':
        cp = PostForm(request.POST, request.FILES)
        if cp.is_valid():
            post = cp.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('dashboard')
    else:
        cp = PostForm()
    return render(request, 'myapp/createpost.html', {'cp': cp})

def user_login(request):
    if request.method == 'POST':
        f = AuthenticationForm(request, data=request.POST)
        if f.is_valid():
            un = f.cleaned_data.get('username')
            pd = f.cleaned_data.get('password')
            m = authenticate(username=un, password=pd)
            if m is not None:
                login(request, m)
                return redirect('dashboard')
    else:
        f = AuthenticationForm()
    return render(request, 'myapp/user_login.html', {'f': f})

def blog_detail(request, blog_id):
    n = get_object_or_404(Post, id=blog_id)
    return render(request, 'myapp/blog_detail.html', {'n': n})

def update_blog(request, blog_id):
    blog = get_object_or_404(Post, id=blog_id, user=request.user)  # Ensure the blog belongs to the user
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=blog)
        if form.is_valid():
            form.save()
            messages.success(request, 'Blog updated successfully!')
            return redirect('dashboard')
    else:
        form = PostForm(instance=blog)
    return render(request, 'myapp/update_blog.html', {'form': form, 'blog': blog})

def delete_blog(request, blog_id):
    blog = get_object_or_404(Post, id=blog_id, user=request.user)  # Ensure the blog belongs to the user
    if request.method == 'POST':
        blog.delete()
        messages.success(request, 'Blog deleted successfully!')
        return redirect('dashboard')
    return render(request, 'myapp/delete_blog.html', {'blog': blog})
