from django.db import models
from django.contrib.auth.models import User
from PIL import Image
from django.core.validators import MinValueValidator

CONDITION = (
    ('Single', "Single"),
    ('Taken', "Taken")
)

GENDER = (
    ('Male', "Male"),
    ('Female', "Female")
)
INTEREST = (
    ('Men', "Men"),
    ('Women', "Women")
)

LEVEL = (
    ('BASIC(pre-school)', "BASIC"),
    ('100L', "100L"),
    ('200L', "200L"),
    ('300L', "300l"),
    ('400L', "400L"),
    ('500L', "500L"),
    ('PG', "Post-Graduate")
)


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(default='default2.png', upload_to='profile_pics/')
    age = models.IntegerField(default=18, validators=[MinValueValidator(18)])
    status = models.CharField(choices=CONDITION, default='Single', max_length=20)
    gender = models.CharField(choices=GENDER, default='Male', max_length=10)
    interested_in = models.CharField(choices=INTEREST, max_length=10)
    campus = models.CharField(max_length=200)
    discipline = models.CharField(max_length=300)
    level = models.CharField(choices=LEVEL, max_length=50)
    bio = models.TextField()
    hobbies = models.CharField(max_length=200)

    def __str__(self):
        return f'{self.user.username} Profile'

  #  def save(self, *args, **kwargs):
   #     super().save(*args, **kwargs)

    #    img = Image.open(self.avatar.path)

     #   if img.height > 300 or img.width > 300:
      #      output_size = (300, 300)
       #     img.thumbnail(output_size)
        #    img.save(self.avatar.path)
