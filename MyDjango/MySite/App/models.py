from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название")
    slug = models.SlugField(unique=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

class Software(models.Model):
    TYPE_CHOICES = [
        ('os', 'Операционные системы'),
        ('graphics', 'Графические редакторы'),
        ('office', 'Офисные пакеты'),
        ('development', 'Разработка'),
        ('security', 'Безопасность'),
        ('multimedia', 'Мультимедиа'),
        ('utilities', 'Утилиты'),
        ('games', 'Игры'),
    ]
    
    name = models.CharField(max_length=200, verbose_name="Название")
    slug = models.SlugField(unique=True)
    description = models.TextField(verbose_name="Описание")
    short_description = models.CharField(max_length=300, verbose_name="Краткое описание")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    image = models.ImageField(upload_to='products/', verbose_name="Изображение", blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")
    software_type = models.CharField(max_length=50, choices=TYPE_CHOICES, verbose_name="Тип ПО")
    developer = models.CharField(max_length=100, verbose_name="Разработчик")
    version = models.CharField(max_length=50, verbose_name="Версия", blank=True)
    release_date = models.DateField(verbose_name="Дата выхода")
    system_requirements = models.TextField(verbose_name="Системные требования", blank=True)
    is_featured = models.BooleanField(default=False, verbose_name="Рекомендуемый")
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Программное обеспечение"
        verbose_name_plural = "Программное обеспечение"
        ordering = ['-created_at']