from django.shortcuts import render

# Create your views here.
def home_view(request):
    context = {
        'related_articles': [
            {
                'title': 'API Rate Limiting',
                'description': 'Learn about request limits and how to handle them properly.',
                'url': '/docs/rate-limiting/',
            },
            {
                'title': 'Webhook Setup',
                'description': 'Configure webhooks to receive real-time notifications.',
                'url': '/docs/webhooks/',
            },
            {
                'title': 'Error Handling',
                'description': 'How to interpret and respond to API error codes.',
                'url': '/docs/error-handling/',
            }
        ]
    }
    return render (request,'knowledge_base.html', context)
