from django.db import models
from ckeditor.fields import RichTextField


content = RichTextField()
image = models.ImageField(upload_to='news/', null=True, blank=True)

class News(models.Model):
    title = models.CharField(max_length=255)
    short_content = models.TextField()
    content = models.TextField()
    image = models.ImageField(upload_to='news/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class SiteSettings(models.Model):
    site_name = models.CharField(max_length=255)
    homepage_title = models.CharField(max_length=255)
    homepage_description = models.TextField()
    footer_text = models.TextField()

    def __str__(self):
        return "Site Settings"