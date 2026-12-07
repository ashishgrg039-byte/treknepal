
from django.shortcuts import render, get_object_or_404
from treks.models import Trek
from blog.models import Post


# 1. Homepage
def home(request):
    treks = Trek.objects.all().order_by('-created_at')[:6]

    return render(request, 'pages/home.html', {
        'treks': treks
    })


# 2. Trek listing page
def trek_list(request):
    treks = Trek.objects.all().order_by('-created_at')

    search = request.GET.get('search', '')
    if search:
        treks = treks.filter(name__icontains=search)

    region = request.GET.get('region', '')
    if region:
        treks = treks.filter(region=region)

    difficulty = request.GET.get('difficulty', '')
    if difficulty:
        treks = treks.filter(difficulty=difficulty)

    regions = Trek.objects.values_list('region', flat=True).distinct()

    return render(request, 'pages/trek_list.html', {
        'treks': treks,
        'regions': regions,
        'search': search,
        'selected_region': region,
        'selected_difficulty': difficulty,
    })


# 3. Individual trek detail page
def trek_detail(request, slug):
    trek = get_object_or_404(Trek, slug=slug)
    reviews = trek.reviews.select_related('user').all()

    return render(request, 'pages/trek_detail.html', {
        'trek': trek,
        'reviews': reviews,
    })


# 4. Blog listing page
def blog_list(request):
    posts = Post.objects.filter(
        status='published'
    ).order_by('-published_at')

    return render(request, 'pages/blog_list.html', {
        'posts': posts
    })


# 5. Individual blog detail page
def post_detail(request, slug):
    post = get_object_or_404(
        Post,
        slug=slug,
        status='published'
    )

    comments = post.comments.filter(
        is_approved=True
    ).select_related('user')

    return render(request, 'pages/post_detail.html', {
        'post': post,
        'comments': comments,
    })


# 6. Login page
def login_page(request):
    return render(request, 'pages/login.html')
