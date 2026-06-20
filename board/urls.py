from django.urls import path

from board.views import PostListView, PostDetail, PostCreate, PostUpdate, UserComments, comment_accept, comment_delete

urlpatterns = [
    path('', PostListView.as_view(), name='post_list'),
    path('<int:pk>/', PostDetail.as_view(), name='post_detail'),
    path('create/', PostCreate.as_view(), name='post_create'),
    path('update/<int:pk>/', PostUpdate.as_view(), name='post_update'),
    path('comments/', UserComments.as_view(), name='comments_list'),
    path('comments/<int:pk>/accept/', comment_accept, name='comment_accept'),
    path('comments/<int:pk>/delete/', comment_delete, name='comment_delete'),
]
