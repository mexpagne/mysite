from django.db import models
from django.contrib.auth.models import User
from PIL import Image
from django.core.validators import MinValueValidator
from django.core.cache import cache
from mysite import settings
import datetime
from django.db.models import Q


CONDITION = (
    ('Single', "Single"),
    ('Dating', "Dating")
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


class ProfileQuerySet(models.QuerySet):
    def search(self, query=None):
        qs = self
        if query is not None:
            or_lookup = (Q(user__icontains=query) |
                         Q(gender__icontains=query) |
                         Q(campus__icontains=query)
                         )
            qs = qs.filter(or_lookup).distinct() # distinct() is often necessary with Q
        return qs


class ProfileManager(models.Manager):
    def get_queryset(self):
        return ProfileQuerySet(self.model, using=self._db)

    def search(self, query=None):
        return self.get_queryset().search(query=query)


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(default='default2.PNG', upload_to='profile_pics/')
    age = models.IntegerField(default=18, validators=[MinValueValidator(18)])
    birthday = models.CharField(max_length=25, null=True)
    status = models.CharField(choices=CONDITION, default='Single', max_length=20)
    gender = models.CharField(choices=GENDER, default='Male', max_length=10)
    interested_in = models.CharField(choices=INTEREST, max_length=10)
    campus = models.CharField(max_length=200)
    discipline = models.CharField(max_length=300)
    level = models.CharField(choices=LEVEL, max_length=50)
    bio = models.TextField()
    hobbies = models.CharField(max_length=200)
    favourites = models.ManyToManyField(
        User, related_name='favourite', default=None, blank=True)
    objects = ProfileManager()
#   friends = models.ManyToManyField("Profile", blank=True)

    def __str__(self):
        return f'{self.user.username} Profile'

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        pic = Image.open(self.avatar.path)

        if pic.height > 300 or pic.width > 300:
            output_size = (300, 300)
            pic.thumbnail(output_size)
            pic.save(self.avatar.path)

    def last_seen(self):
        return cache.get('seen_%s' % self.user.username)

    def online(self):
        if self.last_seen():
            now = datetime.datetime.now()
            if now > self.last_seen() + datetime.timedelta(
                    seconds=settings.USER_ONLINE_TIMEOUT):
                return False
            else:
                return True
        else:
            return False

"""
class FriendRequest(models.Model):
    to_user = models.ForeignKey(User, related_name='to_user')
    from_user = models.ForeignKey(User, related_name='from_user')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "from {}, to {}".format(self.from_user.username, self.to_user.username)
"""