from django.db import models
from ckeditor_uploader.fields import RichTextUploadingField


class News(models.Model):
    title         = models.CharField(max_length=255)
    short_content = models.TextField()
    content       = RichTextUploadingField()
    image         = models.ImageField(upload_to='news/', null=True, blank=True)
    created_at = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name          = "Yangilik"
        verbose_name_plural   = "Yangiliklar"
        ordering              = ['-created_at']


class NewsImage(models.Model):
    """Yangilik uchun qo'shimcha galereya rasmlari."""
    news  = models.ForeignKey(News, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='news_gallery/')
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"Rasm #{self.order} – {self.news.title[:40]}"

    class Meta:
        ordering            = ['order']
        verbose_name        = "Galereya rasmi"
        verbose_name_plural = "Galereya rasmlari"


class SiteSettings(models.Model):
    site_name            = models.CharField(max_length=255)
    homepage_title       = models.CharField(max_length=255)
    homepage_description = models.TextField()
    footer_text          = models.TextField()

    def __str__(self):
        return "Site Settings"

    class Meta:
        verbose_name = "Sayt sozlamalari"