from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView

from board.forms import PostForm, CommentForm
from board.filters import UserCommentFilter
from board.models import Post, Comment


class PostListView(ListView):
    model = Post
    template_name = 'board/post_list.html'
    context_object_name = 'posts'


class PostDetail(DetailView):
    model = Post
    template_name = 'board/post_detail.html'
    context_object_name = 'post'

    def post(self, request, *args, **kwargs):
        post = self.get_object()
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.user = self.request.user
            comment.save()
            send_mail(
                subject='Новый отклик на ваше объявление',
                message=f'Привет, {post.user.username}! На ваше объявление "{post.title}" был оставлен отклик: "{comment.content}"',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[post.user.email],
            )
        return redirect('post_detail', pk=post.id)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = CommentForm()
        return context


class PostCreate(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'board/board_form.html'

    def form_valid(self, form):
        post = form.save(commit=False)
        post.user = self.request.user
        post.save()
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title_message'] = 'Добавление объявления'
        return context


class PostUpdate(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'board/board_form.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title_message'] = 'Изменение объявления'
        return context

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.user


class UserComments(LoginRequiredMixin, ListView):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.filterset = None

    model = Comment
    context_object_name = 'comments'
    template_name = 'board/comment_list.html'

    def get_queryset(self):
        comments = Comment.objects.filter(post__user=self.request.user)
        self.filterset = UserCommentFilter(self.request.GET, queryset=comments, user=self.request.user)
        return self.filterset.qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filterset'] = self.filterset
        return context



def comment_accept(request, pk):
    comment = Comment.objects.get(pk=pk)
    comment.status = True
    comment.save()
    send_mail(
        subject='Принятие вашего отклика',
        message=f'Привет, {comment.user.username}! Ваш отклик: "{comment.content}", был принят автором объявления!',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[comment.user.email],
    )
    return redirect(request.META['HTTP_REFERER'])

def comment_delete(request, pk):
    comment = Comment.objects.get(pk=pk)
    comment.delete()
    return redirect(request.META['HTTP_REFERER'])