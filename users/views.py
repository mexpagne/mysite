from django.shortcuts import render, redirect, reverse, get_object_or_404, HttpResponseRedirect
from django.contrib import messages
from django.views import generic, View
from .forms import RegistrationForm, UserUpdateForm, ProfileUpdateForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Profile
from .tokens import account_activation_token
from django.utils.encoding import force_bytes, force_text
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.contrib.auth.models import User
from django.core.mail import EmailMessage
from django.template.loader import get_template
from django.conf import settings
from django.contrib.auth.forms import AuthenticationForm
from django.core.paginator import Paginator


class RegisterView(View):
    def get(self, request):
        return render(request, 'users/new_register.html', {'form': RegistrationForm()})

    def post(self, request):
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_valid = False
            user.save()
            token = account_activation_token.make_token(user)
            user_id = urlsafe_base64_encode(force_bytes(user.id))
            url = 'http://localhost:8000' + reverse('confirm_email', kwargs={'user_id': user_id, 'token': token})
            message = get_template('users/register_email.html').render({
                'confirm_url': url
            })
            mail = EmailMessage('Campuspal_Online Email Confirmation', message, to=[user.email],
                                from_email=settings.EMAIL_HOST_USER)
            mail.content_subtype = 'html'
            mail.send()

            return render(request, 'users/login.html', {
                'form': AuthenticationForm(),
                'message': f'A confirmation email has been sent to {user.email}. Please confirm to finish registering'
            })

        return render(request, 'users/new_register.html', {'form': form})


class ConfirmRegistrationView(View):
    def get(self, request, user_id, token):
        user_id = force_text(urlsafe_base64_decode(user_id))

        user = User.objects.get(pk=user_id)

        context = {
            'form': AuthenticationForm(),
            'message': 'Registration confirmation error . '
                       'Please click the reset password to generate a new confirmation email.'
        }
        if user and account_activation_token.check_token(user, token):
            user.is_valid = True
            user.save()
            context['message'] = 'Registration is complete. Please login'

        return render(request, 'users/login.html', context)


"""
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
"""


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


@ login_required
def favourite_list(request):
    new = Profile.objects.filter(favourites=request.user)

    paginator = Paginator(new, 2)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'users/favourites.html', {
              'new': new,
              'page_obj': page_obj})


@ login_required
def favourite_add(request, id):
    profile = get_object_or_404(Profile, id=id)
    if profile.favourites.filter(id=request.user.id).exists():
        profile.favourites.remove(request.user)
    else:
        profile.favourites.add(request.user)
    return HttpResponseRedirect(request.META['HTTP_REFERER'])


@ login_required
def delete_user(request):

    if request.method == 'POST':
        user = User.objects.get(username=request.user)
        user.is_active = False
        user.save()
        return redirect('login')

    return render(request, 'users/delete.html')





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
      
      
      --orange: #fd7e14;
  --yellow: #ffc107;
  --green: #28a745;
  --teal: #20c997;
  --cyan: #17a2b8;
  --white: #fff;
  --gray: #6c757d;
  --gray-dark: #343a40;
      
                    <div class="media-body">
                       <div class="card-text">BIO: {{ user.profile.bio }}</div>
                       <p>Age : {{ user.profile.age }}</p><span class="text-muted">{{ user.date_of_birth }}</span>
                       <hr>
                       <p class="text-bold">Gender : {{ user.profile.gender }}</p>
                       <hr>
                       <p>Interested In : {{ user.profile.interested_in }}</p>
                       <hr>
                       <p>Studying : {{ user.profile.discipline }}</p>
                       <hr>
                       <p>At : {{ user.profile.campus }}</p>
                       <hr>
                       <p>Relationship Status : {{ user.profile.status }}</p>
                       <hr>
                       <p>Enjoys : {{ user.profile.hobbies }}</p>
                   </div>
                   
                   
"""
