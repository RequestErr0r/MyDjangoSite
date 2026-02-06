import os
import django
from django.utils import timezone
from datetime import timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'MySite.settings')
django.setup()

from App.models import Category, Software

def clear_database():
    print("🧹 Очистка базы данных...")
    Software.objects.all().delete()
    Category.objects.all().delete()

def create_categories():
    print("📂 Создание категорий...")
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
    
    for cat in categories:
        Category.objects.get_or_create(**cat)
        print(f"  ✓ {cat['name']}")

def create_software():
    print("📦 Создание товаров...")
    
    cat_dict = {cat.slug: cat for cat in Category.objects.all()}
    
    software_list = [
        # Игры
        {
            'name': 'Counter-Strike 2', 'slug': 'counter-strike-2',
            'description': 'Тактический шутер от первого лица.', 'short_description': 'Культовый шутер',
            'price': 1499.00, 'software_type': 'games', 'developer': 'Valve', 'version': '2.0',
            'category': cat_dict['games'], 'system_requirements': 'Windows 10, 8 ГБ ОЗУ',
            'is_featured': True,
        },
        {
            'name': 'Cyberpunk 2077', 'slug': 'cyberpunk-2077',
            'description': 'Ролевая игра в жанре киберпанк.', 'short_description': 'Киберпанк RPG',
            'price': 2999.00, 'software_type': 'games', 'developer': 'CD Projekt Red', 'version': '2.0',
            'category': cat_dict['games'], 'system_requirements': 'Windows 10, 16 ГБ ОЗУ',
            'is_featured': True,
        },
        # Графика
        {
            'name': 'Adobe Photoshop 2024', 'slug': 'adobe-photoshop-2024',
            'description': 'Профессиональный графический редактор.', 'short_description': 'Лидер среди графических редакторов',
            'price': 8999.99, 'software_type': 'graphics', 'developer': 'Adobe Inc.', 'version': '2024',
            'category': cat_dict['graphics'], 'system_requirements': 'Windows 10/11, 8 ГБ ОЗУ',
            'is_featured': True,
        },
        # Офис
        {
            'name': 'Microsoft Office 365', 'slug': 'microsoft-office-365',
            'description': 'Полный пакет офисных приложений.', 'short_description': 'Стандарт для офисной работы',
            'price': 4999.00, 'software_type': 'office', 'developer': 'Microsoft', 'version': '365',
            'category': cat_dict['office'], 'is_featured': True,
        },
        # ОС
        {
            'name': 'Microsoft Windows 11 Pro', 'slug': 'windows-11-pro',
            'description': 'Операционная система Windows.', 'short_description': 'Современная ОС для ПК',
            'price': 14999.00, 'software_type': 'os', 'developer': 'Microsoft', 'version': '11 Pro',
            'category': cat_dict['os'], 'is_featured': True,
        },
        # Разработка
        {
            'name': 'Visual Studio Code', 'slug': 'visual-studio-code',
            'description': 'Редактор кода с поддержкой расширений.', 'short_description': 'Редактор кода от Microsoft',
            'price': 0.00, 'software_type': 'development', 'developer': 'Microsoft', 'version': '1.85',
            'category': cat_dict['development'], 'is_featured': False,
        },
    ]
    
    for i, soft in enumerate(software_list):
        soft['release_date'] = timezone.now().date() - timedelta(days=30 + i)
        Software.objects.get_or_create(slug=soft['slug'], defaults=soft)
        print(f"  ✓ {soft['name']} - {soft['price']} ₽")

def main():
    print("=" * 50)
    print("🔄 СБРОС И СОЗДАНИЕ ТЕСТОВЫХ ДАННЫХ")
    print("=" * 50)
    
    clear_database()
    create_categories()
    create_software()
    
    print("\n✅ ДАННЫЕ СОЗДАНЫ!")
    print(f"Категорий: {Category.objects.count()}")
    print(f"Товаров: {Software.objects.count()}")
    
    print("\n🔍 Примеры поиска:")
    print("  • 'игры' → Counter-Strike 2, Cyberpunk 2077")
    print("  • 'графика' → Adobe Photoshop")
    print("  • 'офис' → Microsoft Office")
    print("  • 'co' → Counter-Strike, Visual Studio Code")

if __name__ == '__main__':
    main()