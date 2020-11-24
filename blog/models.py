from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from PIL import Image
from django.db.models import Q


STATUS = (
    (0, "Draft"),
    (1, "Publish")
)
STATE = (
    ('USED', "USED"),
    ('NEW', "NEW")
)


class PostQuerySet(models.QuerySet):
    def search(self, query=None):
        qs = self
        if query is not None:
            or_lookup = (Q(title__icontains=query) |
                         Q(content__icontains=query) |
                         Q(slug__icontains=query)
                         )
            qs = qs.filter(or_lookup).distinct() # distinct() is often necessary with Q
        return qs


class PostManager(models.Manager):
    def get_queryset(self):
        return PostQuerySet(self.model, using=self._db)

    def search(self, query=None):
        return self.get_queryset().search(query=query)


class Post(models.Model):
    title = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=200, unique=True)
    cover = models.ImageField(default='default1.png', upload_to='images')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blog_posts')
    updated_on = models.DateTimeField(default=timezone.now)
    content = models.TextField()
    created_on = models.DateTimeField(default=timezone.now)
    status = models.IntegerField(choices=STATUS, default=0)
    pinned = models.BooleanField(default=False)
    likes = models.ManyToManyField(User, related_name='likes', default=None, blank=True)
    like_count = models.BigIntegerField(default='0')
    objects = PostManager()

    class Meta:
        ordering = ['-created_on']

    def pin(self):
        self.pinned = True
        self.save()

    def total_likes(self):
        return self.likes.count()

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        from django.urls import reverse

        return reverse('post_detail', args=[self.slug])

    # return reverse("post_detail", kwargs={"slug": str(self.slug)})#17a2b8;

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        img = Image.open(self.cover.path)

        if img.height > 400 or img.width > 300:
            output_size = (400, 400)
            img.thumbnail(output_size)
            img.save(self.cover.path)


class Comment(models.Model):
    post = models.ForeignKey('blog.post', on_delete=models.CASCADE, related_name='comments')
    name = models.CharField(max_length=80)
    email = models.EmailField()
    body = models.TextField()
    created_on = models.DateTimeField(default=timezone.now)
    approved_comment = models.BooleanField(default=False)

    def approve(self):
        self.approved_comment = True
        self.save()

    class Meta:
        ordering = ['-created_on']

    def __str__(self):
        return 'Comment {} by {}'.format(self.body, self.name)


class AirtimeQuerySet(models.QuerySet):
    def search(self, query=None):
        qs = self
        if query is not None:
            or_lookup = (Q(network__icontains=query) |
                         Q(state__icontains=query)
                        )
            qs = qs.filter(or_lookup).distinct() # distinct() is often necessary with Q
        return qs


class AirtimeManager(models.Manager):
    def get_queryset(self):
        return AirtimeQuerySet(self.model, using=self._db)

    def search(self, query=None):
        return self.get_queryset().search(query=query)


class Airtime(models.Model):
    network = models.CharField(max_length=100)
    pin = models.CharField(max_length=100)
    created_on = models.DateTimeField(auto_now_add=True)
    state = models.CharField(choices=STATE, max_length=23)
    used = models.BooleanField(default=False)
    objects = AirtimeManager()

    class Meta:
        ordering = ['-created_on']

    def __str__(self):
        return self.network


