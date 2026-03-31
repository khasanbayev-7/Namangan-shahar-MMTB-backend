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
            "image": n.image.url if n.image else None,
            "created_at": n.created_at.strftime("%d.%m.%Y"),
        }
        for n in news_qs
    ]
    return JsonResponse(data, safe=False)

def news_detail(request, id):
    news = get_object_or_404(News, id=id)
    data = {
        "id": news.id,
        "title": news.title,
        "short_content": news.short_content,
        "content": news.content,   # CKEditor HTML matni
        "image": news.image.url if news.image else None,
        "created_at": news.created_at.strftime("%d.%m.%Y"),
    }
    return JsonResponse(data)