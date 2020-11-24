from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile
from django.core.files.images import get_image_dimensions


# class UserProfileForm(forms.ModelForm):
#   class Meta:
#      model = Profile
class RegistrationForm(UserCreationForm):
    first_name = forms.CharField(max_length=30, required=False, help_text='Optional')
    last_name = forms.CharField(max_length=30, required=False, help_text='Optional')
    email = forms.EmailField(max_length=200, help_text='Enter a valid email address')
    date_of_birth = forms.CharField(max_length=30, required=True, help_text='Enter in this format-> dd/mm/yyyy')

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username', 'email', 'date_of_birth', 'password1', 'password2']


"""
class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(max_length=200, help_text='Enter a valid email address')

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
"""


class UserUpdateForm(forms.ModelForm):
    email = forms.EmailField()
    date_of_birth = forms.CharField()

    class Meta:
        model = User
        fields = ['username', 'email', 'date_of_birth']


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['avatar', 'age', 'level', 'bio', 'status', 'discipline', 'hobbies', 'campus',
                  'gender', 'interested_in']

        def clean_avatar(self):
            avatar = self.cleaned_data['avatar']

            try:
                w, h = get_image_dimensions(avatar)

                # validate dimensions
                max_width = max_height = 100
                if w > max_width or h > max_height:
                    raise forms.ValidationError(
                        u'Please use an image that is '
                        '%s x %s pixels or smaller.' % (max_width, max_height))

                # validate content type
                main, sub = avatar.content_type.split('/')
                if not (main == 'image' and sub in ['jpeg', 'pjpeg', 'gif', 'png']):
                    raise forms.ValidationError(u'Please use a JPEG, '
                                                'GIF or PNG image.')

                # validate file size
                if len(avatar) > (20 * 1024):
                    raise forms.ValidationError(
                        u'Avatar file size may not exceed 20k.')

            except AttributeError:
                """
                Handles case when we are updating the user profile
                and do not supply a new avatar
                """
                pass

            return avatar
