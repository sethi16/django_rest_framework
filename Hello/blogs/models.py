from django.db import models

class blog(models.Model):
    blogtitle = models.CharField(max_length=20)
    blogbody = models.CharField(max_length=20)
    blogauthor = models.CharField(max_length=20)

    def __str__(self):
        return self.blogtitle


class comments(models.Model):
    commentbody = models.ForeignKey(blog, on_delete=models.CASCADE, related_name='comments')
    commentauthor = models.TextField()

    def __str__(self):
        return self.commentauthor
