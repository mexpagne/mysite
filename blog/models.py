from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from PIL import Image

STATUS = (
    (0, "Draft"),
    (1, "Publish")
)
STATE = (
    ('USED', "USED"),
    ('NEW', "NEW")
)


class Post(models.Model):
    title = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=200, unique=True)
    cover = models.ImageField(default='default1.png', upload_to='images')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blog_posts')
    updated_on = models.DateTimeField(default=timezone.now)
    content = models.TextField()
    created_on = models.DateTimeField(default=timezone.now)
    status = models.IntegerField(choices=STATUS, default=0)
    likes = models.ManyToManyField(User, related_name='likes', default=None, blank=True)
    like_count = models.BigIntegerField(default='0')

    class Meta:
        ordering = ['-created_on']

    def total_likes(self):
        return self.likes.count()

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        from django.urls import reverse

        return reverse('blog:post_detail', args=[self.slug])
       # return reverse("post_detail", kwargs={"slug": str(self.slug)})

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        img = Image.open(self.cover.path)

        if img.height > 400 or img.width > 300:
            output_size = (400, 400)
            img.thumbnail(output_size)
            img.save(self.cover.path)


"""
class Like(models.Model):
    post = models.OneToOneField(Post, related_name="likes", on_delete=models.CASCADE)
    users = models.ManyToManyField(User, related_name='requirement_post_likes')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.post.post)


class DisLike(models.Model):
    post = models.OneToOneField(Post, related_name="dis_likes", on_delete=models.CASCADE)
    users = models.ManyToManyField(User, related_name='requirement_post_dis_likes')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.post.post)
        
    def get_total_likes(self):
        return self.likes.users.count()

    def get_total_dis_likes(self):
        return self.dis_likes.users.count()

"""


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


class Airtime(models.Model):
    network = models.CharField(max_length=100)
    pin = models.IntegerField()
    created_on = models.DateTimeField(auto_now_add=True)
    state = models.CharField(choices=STATE, max_length=23)

    class Meta:
        ordering = ['-created_on']

    def __str__(self):
        return self.network

"""
<span class="pointer">
                              {% if request.user in object.likes.users.all %}
                              <!-- already liked-->
                              <a href="{% url 'requirement_post_vote' post_id=object.slug opinion='like' %}">
                                  <i data-toggle="tooltip" data-placement="bottom" title="Unlike"
                                         class="like fas fa-thumbs-up pr-2">
                                      <span>{{ object.get_total_likes }}</span>
                                  </i>
                              </a>
                              {% else %}
                              <!-- not liked-->
                              <a href="{% url 'requirement_post_vote' post_id=object.slug opinion='like' %}">
                                  <i data-toggle="tooltip" data-placement="bottom" title="Like"
                                         class="default-icon fas fa-thumbs-up pr-2">
                                      <span>{% if object.get_total_likes %}{{object.get_total_likes}} {% else %} 0
                                          {% endif %}</span></i>
                              </a>
                              {% endif %}
                          </span>
                          <span class="ml-3 pointer">
                              {% if request.user in object.dis_likes.users.all %}
                              <a href="{% url 'requirement_post_vote' post_id=object.slug opinion='dis_like' %}">
                                  <i data-toggle="tooltip" data-placement="bottom" title="I dislike this"
                                         class="dislike fas fa-thumbs-down pr-2">
                                      <span>{{ object.get_total_dis_likes }}</span>
                                  </i>
                              </a>
                              {% else %}
                                <a href="{% url 'requirement_post_vote' post_id=object.slug opinion='dis_like' %}">
                                  <i data-toggle="tooltip" data-placement="bottom" title="I dislike this"
                                         class="default-icon fas fa-thumbs-down pr-2">
                                      <span>{% if object.get_total_dis_likes %}{{object.get_total_dis_likes}} {% else %} 0
                                          {% endif %}</span></i>
                              </a>
                              {% endif %}
                          </span>
"""