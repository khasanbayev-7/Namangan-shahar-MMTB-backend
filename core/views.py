from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from .models import News


def news_list(request):
    news_qs = News.objects.all().order_by('-created_at')
    data = [
        {
            "id": n.id,
            "title": n.title,
            "short_content": n.short_content,
            "image": request.build_absolute_uri(n.image.url) if n.image else None,
            "created_at": n.created_at.strftime("%d.%m.%Y"),
        }
        for n in news_qs
    ]
    return JsonResponse(data, safe=False)


def news_detail(request, id):
    news = get_object_or_404(News, id=id)

    # Galereya rasmlari (NewsImage modeli, related_name='images')
    gallery_images = [
        {
            "id": img.id,
            "image": request.build_absolute_uri(img.image.url),
            "order": img.order,
        }
        for img in news.images.all()
    ]

    data = {
        "id": news.id,
        "title": news.title,
        "short_content": news.short_content,
        "content": news.content,
        "image": request.build_absolute_uri(news.image.url) if news.image else None,
        "images": gallery_images,        # <-- yangi galereya rasmlari
        "created_at": news.created_at.strftime("%d.%m.%Y"),
    }
    return JsonResponse(data)