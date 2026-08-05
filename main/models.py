from django.db import models

class Contact(models.Model):
    first_name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=20)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Blog(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='blog/')
    author =models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    content = models.TextField(max_length=20)
    created_at = models.DateField(auto_now_add=True)

    def ___str___(self):
        return self.title
    