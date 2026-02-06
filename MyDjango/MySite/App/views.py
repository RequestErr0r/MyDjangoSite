from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.http import JsonResponse
from .models import Software, Category

def index(request):
    return render(request, 'App/index.html', {
        'featured_software': Software.objects.filter(is_featured=True)[:6],
        'categories': Category.objects.all(),
    })

def catalog(request):
    query = request.GET.get('q', '').strip()
    software_list = Software.objects.all()
    
    if query:
        query_lower = query.lower()
        type_mapping = {
            'игры': 'games', 'графика': 'graphics', 'офис': 'office',
            'разработка': 'development', 'безопасность': 'security',
            'ос': 'os', 'операционные системы': 'os',
            'мультимедиа': 'multimedia', 'утилиты': 'utilities',
        }
        
        search_q = Q()
        search_q |= Q(name__icontains=query)
        search_q |= Q(description__icontains=query)
        search_q |= Q(short_description__icontains=query)
        search_q |= Q(developer__icontains=query)
        search_q |= Q(category__name__icontains=query)
        
        if query_lower in type_mapping:
            search_q |= Q(software_type=type_mapping[query_lower])
        else:
            search_q |= Q(software_type__icontains=query_lower)
        
        software_list = software_list.filter(search_q).distinct()
    
    return render(request, 'App/catalog.html', {
        'software_list': software_list,
        'query': query,
        'categories': Category.objects.all(),
    })

def product_detail(request, slug):
    software = get_object_or_404(Software, slug=slug)
    return render(request, 'App/product_detail.html', {
        'software': software,
        'related_software': Software.objects.filter(category=software.category).exclude(id=software.id)[:3],
    })

def cart(request):
    return render(request, 'App/cart.html')

def search_autocomplete(request):
    query = request.GET.get('q', '').strip().lower()
    if len(query) >= 2:
        type_mapping = {
            'игры': 'games', 'графика': 'graphics', 'офис': 'office',
            'разработка': 'development', 'безопасность': 'security',
            'ос': 'os', 'мультимедиа': 'multimedia', 'утилиты': 'utilities',
        }
        
        search_q = Q()
        search_q |= Q(name__icontains=query)
        search_q |= Q(developer__icontains=query)
        search_q |= Q(category__name__icontains=query)
        
        if query in type_mapping:
            search_q |= Q(software_type=type_mapping[query])
        
        results = Software.objects.filter(search_q)[:8]
        suggestions = [
            {
                'name': item.name,
                'category__name': item.category.name,
                'software_type': item.get_software_type_display(),
                'slug': item.slug
            } for item in results
        ]
        return JsonResponse(suggestions, safe=False)
    
    return JsonResponse([], safe=False)