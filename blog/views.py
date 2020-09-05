from django.views import generic
from .models import Post, Airtime
from .forms import CommentForm
from django.shortcuts import render, get_object_or_404, redirect


class PostListView(generic.ListView):
    queryset = Post.objects.filter(status=1).order_by('-created_on')
    template_name = 'blog/index.html'
    context_object_name = 'posts'
    paginate_by = 5


class PostDetailView(generic.DetailView):
    model = Post
    template_name = 'blog/post_detail.html'


def add_comment_to_post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    comments = post.comments.filter(approved_comment=True)
    new_comment = None
    if request.method == 'POST':
        comment_form = CommentForm(data=request.POST)
        if comment_form.is_valid():
            new_comment = comment_form.save(commit=False)
            new_comment.post = post
            new_comment.save()
            return redirect('post_detail', slug=post.slug)
    else:
            comment_form = CommentForm()

    return render(request, 'blog/add_comment_to_post.html', {
                                           'post': post,
                                           'comments': comments,
                                           'new_comment': new_comment,
                                           'comment_form': comment_form})


class AirtimeListView(generic.ListView):
    queryset = Airtime.objects.order_by('-created_on')
    template_name = 'blog/sidebar.html'
    context_object_name = 'airtime_list'
