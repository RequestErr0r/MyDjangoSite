import os
import django
from django.utils import timezone
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'MySite.settings')
django.setup()

from App.models import Category, Software

def create_categories():
    categories = [
        {'name': 'Операционные системы', 'slug': 'os'},
        {'name': 'Графические редакторы', 'slug': 'graphics'},
        {'name': 'Офисные пакеты', 'slug': 'office'},
        {'name': 'Средства разработки', 'slug': 'development'},
        {'name': 'Антивирусы', 'slug': 'security'},
        {'name': 'Мультимедиа', 'slug': 'multimedia'},
        {'name': 'Игры', 'slug': 'games'},
        {'name': 'Утилиты', 'slug': 'utilities'},
    ]
    
    for cat_data in categories:
        cat, created = Category.objects.get_or_create(
            name=cat_data['name'],
            slug=cat_data['slug']
        )
        if created:
            print(f"Создана категория: {cat.name}")
    
    return Category.objects.all()

def create_software(categories):
    cat_dict = {cat.slug: cat for cat in categories}
    
    software_list = [
        {
            'name': 'Adobe Photoshop 2024',
            'slug': 'adobe-photoshop-2024',
            'description': 'Профессиональный графический редактор для работы с растровой графикой. Включает все современные инструменты для дизайна, ретуширования и композитинга.',
            'short_description': 'Лидер среди графических редакторов',
            'price': 8999.99,
            'software_type': 'graphics',
            'developer': 'Adobe Inc.',
            'version': '2024',
            'category': cat_dict['graphics'],
            'system_requirements': 'Windows 10/11, 8 ГБ ОЗУ, 4 ГБ на диске',
            'is_featured': True,
        },
        {
            'name': 'Microsoft Windows 11 Pro',
            'slug': 'windows-11-pro',
            'description': 'Последняя версия операционной системы Windows с обновленным интерфейсом, улучшенной производительностью и безопасностью.',
            'short_description': 'Современная ОС для ПК',
            'price': 14999.00,
            'software_type': 'os',
            'developer': 'Microsoft',
            'version': '11 Pro',
            'category': cat_dict['os'],
            'system_requirements': '1 ГГц процессор, 4 ГБ ОЗУ, 64 ГБ на диске',
            'is_featured': True,
        },
        {
            'name': 'Microsoft Office 365',
            'slug': 'microsoft-office-365',
            'description': 'Полный пакет офисных приложений включая Word, Excel, PowerPoint, Outlook с подпиской на 1 год.',
            'short_description': 'Стандарт для офисной работы',
            'price': 4999.00,
            'software_type': 'office',
            'developer': 'Microsoft',
            'version': '365',
            'category': cat_dict['office'],
            'system_requirements': 'Windows 10/11 или macOS',
            'is_featured': True,
        },
        {
            'name': 'PyCharm Professional 2023',
            'slug': 'pycharm-professional-2023',
            'description': 'IDE для профессиональной разработки на Python с поддержкой Django, Flask, научных библиотек и веб-разработки.',
            'short_description': 'Лучшая IDE для Python',
            'price': 6999.00,
            'software_type': 'development',
            'developer': 'JetBrains',
            'version': '2023.3',
            'category': cat_dict['development'],
            'system_requirements': '4 ГБ ОЗУ, 2.5 ГБ на диске',
            'is_featured': False,
        },
        {
            'name': 'Adobe Premiere Pro',
            'slug': 'adobe-premiere-pro',
            'description': 'Профессиональная программа для видеомонтажа с поддержкой 4K, 8K и HDR видео.',
            'short_description': 'Профессиональный видеоредактор',
            'price': 7999.00,
            'software_type': 'multimedia',
            'developer': 'Adobe Inc.',
            'version': '2024',
            'category': cat_dict['multimedia'],
            'system_requirements': '16 ГБ ОЗУ, GPU 2 ГБ',
            'is_featured': True,
        },
        {
            'name': 'Kaspersky Internet Security',
            'slug': 'kaspersky-internet-security',
            'description': 'Комплексная защита от вирусов, троянов, фишинга и онлайн-угроз на 3 устройствах.',
            'short_description': 'Защита от интернет-угроз',
            'price': 1999.00,
            'software_type': 'security',
            'developer': 'Kaspersky Lab',
            'version': '2024',
            'category': cat_dict['security'],
            'system_requirements': 'Windows 7/8/10/11',
            'is_featured': False,
        },
        {
            'name': 'Adobe Illustrator 2024',
            'slug': 'adobe-illustrator-2024',
            'description': 'Векторный графический редактор для создания логотипов, иконок, рисунков и типографики.',
            'short_description': 'Векторная графика',
            'price': 8999.00,
            'software_type': 'graphics',
            'developer': 'Adobe Inc.',
            'version': '2024',
            'category': cat_dict['graphics'],
            'system_requirements': '8 ГБ ОЗУ, 2 ГБ на диске',
            'is_featured': True,
        },
        {
            'name': 'Visual Studio Code',
            'slug': 'visual-studio-code',
            'description': 'Бесплатный редактор кода с поддержкой дебаггинга, Git и расширений для любых языков.',
            'short_description': 'Редактор кода от Microsoft',
            'price': 0.00,
            'software_type': 'development',
            'developer': 'Microsoft',
            'version': '1.85',
            'category': cat_dict['development'],
            'system_requirements': 'Любая современная ОС',
            'is_featured': False,
        },
        {
            'name': 'WinRAR',
            'slug': 'winrar',
            'description': 'Архиватор файлов с поддержкой RAR, ZIP, 7Z и других форматов.',
            'short_description': 'Надежный архиватор',
            'price': 999.00,
            'software_type': 'utilities',
            'developer': 'RARLAB',
            'version': '6.24',
            'category': cat_dict['utilities'],
            'system_requirements': 'Windows',
            'is_featured': False,
        },
        {
            'name': 'Counter-Strike 2',
            'slug': 'counter-strike-2',
            'description': 'Компьютерная игра в жанре многопользовательского тактического шутера от первого лица.',
            'short_description': 'Культовый шутер',
            'price': 1499.00,
            'software_type': 'games',
            'developer': 'Valve',
            'version': '2',
            'category': cat_dict['games'],
            'system_requirements': 'Windows 10, 8 ГБ ОЗУ, GTX 1060',
            'is_featured': True,
        },
    ]
    
    for soft_data in software_list:
        soft_data['release_date'] = timezone.now().date() - timedelta(days=30)
        
        soft, created = Software.objects.get_or_create(
            slug=soft_data['slug'],
            defaults=soft_data
        )
        
        if created:
            print(f"Создан товар: {soft.name} - {soft.price} ₽")
        else:
            print(f"Товар уже существует: {soft.name}")

def main():
    print("Начало создания тестовых данных...")
    
    categories = create_categories()
    create_software(categories)
    
    print("\n✅ Тестовые данные успешно созданы!")
    print(f"Категорий: {Category.objects.count()}")
    print(f"Товаров: {Software.objects.count()}")
    
    featured = Software.objects.filter(is_featured=True)
    print(f"\nРекомендованных товаров: {featured.count()}")
    for item in featured:
        print(f"  • {item.name} ({item.get_software_type_display()}) - {item.price} ₽")

if __name__ == '__main__':
    main()