from django.db import models


class Category(models.Model):
  title = models.CharField(max_length=150, db_index=True, verbose_name='Наименование категории')

  def __str__(self):
    return self.title

  class Meta:
    verbose_name = 'Категория'
    verbose_name_plural = 'Категории'
    ordering = ['title']


class News(models.Model):
  title = models.CharField(max_length=150, verbose_name='Наименование')
  content = models.TextField(blank=True, verbose_name='Контент')
  created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата публикации')
  updated_at = models.DateTimeField(auto_now=True, verbose_name='Обновлено')
  photo = models.ImageField(upload_to='photos/%Y/%m/$d', verbose_name='Фото', blank=True)
  is_published = models.BooleanField(default=True, verbose_name='Опубликовано')
  category = models.ForeignKey(Category, on_delete=models.PROTECT, null=True, verbose_name='Категория 1')

  def my_func(self):
    return "Последние новости"

  def __str__(self):
    return self.title

  class Meta:
    verbose_name = 'Новость'
    verbose_name_plural = 'Новости'
    ordering = ['-created_at']


class Course(models.Model):
  title = models.CharField(max_length=100, db_index=True, verbose_name='Наименование курса')
  description = models.TextField(verbose_name='Описание курса')
  teacher = models.CharField(max_length=50, verbose_name='Преподаватель курса')
  price = models.IntegerField(verbose_name='Стоимость курса')

  def __str__(self):
    return self.title

  class Meta:
    verbose_name = 'Курс'
    verbose_name_plural = 'Курсы'
    ordering = ['title']


class Lesson(models.Model):
  title = models.CharField(max_length=100, verbose_name='Название урока')
  content = models.TextField(verbose_name='Содержание')
  length = models.IntegerField(verbose_name='Длительность урока')
  number = models.IntegerField(verbose_name='Номер урока')
  course = models.ForeignKey(Course, on_delete=models.CASCADE, verbose_name='Курс 1')

  def __str__(self):
    return self.title

  class Meta:
    verbose_name = 'Урок'
    verbose_name_plural = 'Уроки'
    ordering = ['number']
