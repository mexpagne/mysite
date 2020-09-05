from . import views
from django.urls import path

urlpatterns = [
    path('', views.PostListView.as_view(), name='blog-home'),
    path('<slug:slug>/', views.PostDetailView.as_view(), name='post_detail'),
    path('<slug:slug>/comment/', views.add_comment_to_post, name='add_comment_to_post'),
# path('<slug:slug>/', views.post_detail, name='post_detail'),
    path('airtime/', views.AirtimeListView.as_view(), name='airtime'),
]
