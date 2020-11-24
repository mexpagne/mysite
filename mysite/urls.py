"""mysite URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include, re_path
from django.contrib.sitemaps.views import sitemap
from blog.sitemaps import Postsitemap
from django.conf import settings
from django.conf.urls.static import static
from users import views as user_views
from django.contrib.auth import views as auth_views

sitemaps = {
    "posts": Postsitemap,
}
urlpatterns = [
    path('admin/', admin.site.urls),
    path('fav/<int:id>/', user_views.favourite_add, name='favourite_add'),
    path('register/', user_views.RegisterView.as_view(), name='register'),
    path('confirm-email/<str:user_id>/<str:token>/', user_views.ConfirmRegistrationView.as_view(), name='confirm_email'),
    #    path('register/', user_views.register, name='register'),
    path('profile/', user_views.profile, name='profile'),
    path('profile/favourites/', user_views.favourite_list, name='favourite_list'),
    path('profile/delete/', user_views.delete_user, name='delete_user'),
    path('user-profiles/<str:gender>/', user_views.UserList.as_view(), name='user_list'),
    #    path('male-user-profiles/', user_views.MaleUserList.as_view(), name='male_user_list'),
    #    path('female-user-profiles/', user_views.FemaleUserList.as_view(), name='female_user_list'),
    path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(template_name='users/logout.html'), name='logout'),
    path('password-reset/', auth_views.PasswordResetView.as_view(template_name='users/password_reset.html'),
         name='password_reset'),
    path('password-reset/done/',
         auth_views.PasswordResetDoneView.as_view(template_name='users/password_reset_done.html'),
         name='password_reset_done'),
    path('password-reset-confirm/<uidb64>/<token>/',
         auth_views.PasswordResetConfirmView.as_view(template_name='users/password_reset_confirm.html'),
         name='password_reset_confirm'),
    path('password-reset-complete/',
         auth_views.PasswordResetCompleteView.as_view(template_name='users/password_reset_complete.html'),
         name='password_reset_complete'),
    path('messages/', include('postman.urls', namespace='postman')),
    path('', include('blog.urls')),
    re_path("sitemaps.xml", sitemap, {"sitemaps": sitemaps}, name="sitemap"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
