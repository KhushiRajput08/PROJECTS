from django.utils import timezone
from django.db import models



class PostComment(models.Model):
    user_id = models.CharField(max_length=100,default=0, verbose_name="User ID")
    post_id = models.IntegerField(verbose_name="Post ID")
    message = models.TextField(verbose_name="Comment")
    date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Review {self.id} - User {self.user_id}"

class User(models.Model):
    username = models.CharField(max_length=20,unique='True')
    first_name = models.CharField(max_length=89)
    last_name = models.CharField(max_length=88)
    email = models.EmailField(max_length=90,unique='True')
    birthdate = models.DateField(max_length=10, null='True')
    country = models.CharField(max_length=90, null='True')
    state = models.CharField(max_length=90, null='True')
    city = models.CharField(max_length=90, null='True')
    mobile_no = models.CharField(max_length=90, null='True')
    pass1 = models.CharField(max_length=90)
    is_banned = models.BooleanField(default=False)

    def __str__(self):
        return self.username


class Post(models.Model):
    author_id = models.ForeignKey(User, on_delete=models.CASCADE, null="False")
    content = models.TextField(null='False')
    image_path = models.ImageField(upload_to="static/post_uploaded_images",null="True")
    date = models.DateTimeField(default=timezone.now)
    classification_text = models.CharField(max_length=10)
    is_accepted = models.BooleanField(default="True")

class AdminData(models.Model):
    Username = models.CharField(max_length=80,unique='True')
    first_name = models.CharField(max_length=89)
    last_name = models.CharField(max_length=88)
    email = models.EmailField(max_length=90)
    mobile_no = models.CharField(max_length=90, null='True')
    pass1 = models.CharField(max_length=90)


    def __str__(self):
        return self.Username


class RejectedPost(models.Model):
    original_post_id = models.IntegerField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    image_path = models.ImageField(upload_to="static/rejected_images", null=True, blank=True)
    classification_text = models.CharField(max_length=50)
    rejected_reason = models.TextField(null=True, blank=True)
    rejected_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Rejected Post {self.original_post_id} by {self.author.username}"

