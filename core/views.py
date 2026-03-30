from django.http import JsonResponse
from .models import News
from django.shortcuts import get_object_or_404


def news_list(request):
    data = list(News.objects.values())
    return JsonResponse(data, safe=False)


def news_detail(request, id):
    news = get_object_or_404(News, id=id)
    data = {
        "id": news.id,
        "title": news.title,
        "content": news.content,
        "image": news.image.url if news.image else None,
        "created_at": news.created_at,
    }
    return JsonResponse(data)