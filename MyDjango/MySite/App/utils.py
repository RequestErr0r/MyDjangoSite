from django.db.models import Q
from .models import Software

def search_software(query, category_filter='', type_filter=''):
    """
    Улучшенный поиск ПО с поддержкой регистронезависимого поиска
    """
    software_list = Software.objects.all()
    
    # Нормализуем запрос
    query = query.strip().lower()
    
    if query:
        # Создаем базовый Q-объект для поиска
        search_q = Q()
        
        # Основной поиск
        search_q |= Q(name__icontains=query)
        search_q |= Q(description__icontains=query)
        search_q |= Q(short_description__icontains=query)
        search_q |= Q(developer__icontains=query)
        search_q |= Q(category__name__icontains=query)
        search_q |= Q(software_type__icontains=query)
        
        # Поиск по русским названиям типов
        type_mapping = {
            'игры': 'games',
            'графика': 'graphics',
            'графические редакторы': 'graphics',
            'офис': 'office',
            'офисные пакеты': 'office',
            'разработка': 'development',
            'средства разработки': 'development',
            'безопасность': 'security',
            'антивирусы': 'security',
            'ос': 'os',
            'операционные системы': 'os',
            'операционная система': 'os',
            'мультимедиа': 'multimedia',
            'утилиты': 'utilities',
        }
        
        # Добавляем поиск по переведенным типам
        if query in type_mapping:
            search_q |= Q(software_type=type_mapping[query])
        
        # Поиск по отдельным словам
        words = query.split()
        if len(words) > 1:
            for word in words:
                if len(word) >= 2:
                    search_q |= Q(name__icontains=word)
                    search_q |= Q(developer__icontains=word)
                    search_q |= Q(category__name__icontains=word)
        
        # Применяем фильтр
        software_list = software_list.filter(search_q).distinct()
    
    # Применяем дополнительные фильтры
    if category_filter:
        software_list = software_list.filter(category__slug=category_filter)
    
    if type_filter:
        software_list = software_list.filter(software_type=type_filter)
    
    return software_list