from django.shortcuts import render, redirect
from django.contrib import messages
from django.views import generic
from .forms import UserRegisterForm, UserUpdateForm, ProfileUpdateForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Profile


def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Hello! Your Account Has Been created You Can Now Login')
            return redirect('login')
    else:
        form = UserRegisterForm()

    return render(request, 'users/register.html', {'form': form})


@login_required()
def profile(request):
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, f'Your Account Has Been Updated!')
            return redirect('profile')

    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=request.user.profile)

    context = {
        'u_form': u_form,
        'p_form': p_form
    }

    return render(request, 'users/profile.html', context)


class UserList(LoginRequiredMixin, generic.ListView):
    def get_queryset(self):
        return Profile.objects.filter(gender=self.kwargs['gender']).order_by('-age')

    template_name = 'users/user_profiles.html'
    context_object_name = 'selected_users'
    paginate_by = 6


"""
class FemaleUserList(LoginRequiredMixin, generic.ListView):
      queryset = Profile.objects.filter(gender=‘Female’).order_by(’-age’)
      template_name = ‘users/female_user_profiles.html’
      context_object_name = ‘female_users’
      paginate_by = 6


class MaleUserList(LoginRequiredMixin, generic.ListView):
      queryset = Profile.objects.filter(gender=‘Male’).order_by(’-age’)
      template_name = ‘users/male_user_profiles.html’
      context_object_name = ‘male_users’
      paginate_by = 6
"""
