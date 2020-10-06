from django.views import generic, View
from .models import Post, Airtime
from .forms import CommentForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect, JsonResponse
from django.views.decorators.csrf import csrf_protect
from django.urls import reverse


class PostListView(generic.ListView):
    queryset = Post.objects.filter(status=1).order_by('-created_on')
    template_name = 'blog/index.html'
    context_object_name = 'posts'
    paginate_by = 5


class PostDetailView(generic.DetailView):
    model = Post
    template_name = 'blog/post_detail.html'


# @csrf_protect
@login_required
def like(request):
    if request.POST.get('action') == 'post':
        result = ''
        id = int(request.POST.get('postid'))
        post = get_object_or_404(Post, id=id)
        if post.likes.filter(id=request.user.id).exists():
            post.likes.remove(request.user)
            post.like_count -= 1
            result = post.like_count
            post.save()
        else:
            post.likes.add(request.user)
            post.like_count += 1
            result = post.like_count
            post.save()

        return JsonResponse({'result': result, })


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


class AirtimeListView(LoginRequiredMixin, generic.ListView):
    queryset = Airtime.objects.order_by('-created_on')
    template_name = 'blog/sidebar.html'
    context_object_name = 'airtime_list'


"""
def LikeView(request):
    post = get_object_or_404(Post, id=request.POST.get('post_id'))
    is_liked = False
    if post.likes.filter(id=request.user.id).exists():
        post.likes.remove(request.user)
        is_liked = False
    else:
        post.likes.add(request.user)
        is_liked = True
    return HttpResponseRedirect(reverse(post.get_absolute_url()))
@login_required
def postpreference(request, postid, userpreference):
    if request.method == "POST":
        post = get_object_or_404(Post, id=postid)


        try:
            obj = Preference.objects.get(user=request.user, post=post)
            valueobj = obj.value #value of userpreference
            valueobj = int(valueobj)
            userpreference = int(userpreference)
            if valueobj != userpreference:
                obj.delete()

                upref = Preference()
                upref.user = request.user

                upref.post = post
                upref.value = userpreference

                if userpreference == 1 and valueobj != 1:
                    post.likes += 1
                    post.dislikes -= 1
                elif userpreference == 2 and valueobj != 2:
                    post.dislikes += 1
                    post.likes -= 1

                upref.save()
                post.save()

                context = {'post': post, 'postid':postid}
                return render(request, 'blog/post_detail.html', context)

            elif valueobj == userpreference:
                obj.delete()

                if userpreference == 1:
                    post.likes -= 1
                elif userpreference == 2:
                    post.dislikes -= 1
                post.save()

                context = {'post': post, 'postid': postid}
                return render(request, 'blog/post_detail.html', context)

        except Preference.DoesNotExist:
            upref = Preference()

            upref.user = request.user
            upref.post = post
            upref.value = userpreference
            userpreference = int(userpreference)

            if userpreference == 1:
                post.likes += 1
            elif userpreference == 2:
                post.dislikes += 1
            upref.save()

            post.save()

            context = {'post': post,
                       'postid': postid}
            return render(request, 'blog/post_detail.html', context)
    else:
        post = get_object_or_404(Post, id=postid)
        context = {'post': post,
                   'postid': postid}
        return render(request, 'blog/post_detail.html', context)
"""

"""
class UpdatePostVote(LoginRequiredMixin, View):
    login_url = '/login/'
    redirect_field_name = 'next'

    def get(self, request, *args, **kwargs):
        post_id = self.kwargs.get('post_id', None)
        opinion = self.kwargs.get('opinion', None)

        post = get_object_or_404(Post, id=post_id)

        try:
            # if child Like model doesnot exist then create
            post.dis_likes
        except Post.likes.RelatedObjectDoesNotExist as identifier:
            DisLike.objects.create(post=post)

        try:
            # if child Like model doesnot exist then create
            post.likes
        except Post.likes.RelatedObjectDoesNotExist as identifier:
            Like.objects.create(post=post)

        if opinion.lower() == 'like':

            if request.user in post.likes.users.all():
                post.likes.users.remove(request.user)
            else:
                post.likes.users.add(request.user)
                post.dis_likes.users.remove(request.user)

        elif opinion.lower() == 'dis_like':

            if request.user in post.dis_likes.users.all():
                post.dis_likes.users.remove(request.user)
            else:
                post.dis_likes.users.add(request.user)
                post.likes.users.remove(request.user)

        else:
            return HttpResponseRedirect(reverse('post_detail', kwargs={'slug': post.slug}))
        return HttpResponseRedirect(reverse('post_detail', kwargs={'slug': post.slug}))
"""
