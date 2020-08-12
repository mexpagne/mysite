from django.views import generic
from .models import Post, Airtime
from .forms import CommentForm
from django.shortcuts import render, get_object_or_404


class PostListView(generic.ListView):
    queryset = Post.objects.filter(status=1).order_by('-created_on')
    template_name = 'blog/index.html'
    context_object_name = 'posts'
    paginate_by = 3


class PostDetailView(generic.DetailView):
    model = Post
    template_name = 'blog/post_detail.html'


def post_detail(request, slug):
    template_name = 'blog/post_detail.html'
    post = get_object_or_404(Post, slug=slug)
    comments = post.comments.filter(active=True)
    new_comment = None
    if request.method == 'POST':
        comment_form = CommentForm(data=request.POST)
        if comment_form.is_valid():
            new_comment = comment_form.save(commit=False)
            new_comment.post = post
            new_comment.save()
        else:
            comment_form = comment_form()

    return render(request, template_name, {'post': post,
                                           'comments': comments,
                                           'new_comment': new_comment,
                                           'comment_form': comment_form})


class AirtimeListView(generic.ListView):
    queryset = Airtime.objects.order_by('-created_on')
    template_name = 'blog/sidebar.html'
    context_object_name = 'airtime_list'
