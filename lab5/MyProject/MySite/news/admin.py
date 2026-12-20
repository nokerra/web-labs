from django.contrib import admin
from .models import News, Category, Course, Lesson


class NewsAdmin(admin.ModelAdmin):
  list_display = ('id', 'title', 'category', 'created_at', 'updated_at', 'is_published')
  list_display_links = ('id', 'title')
  search_fields = ('title', 'content')
  list_editable = ('is_published',)
  list_filter = ('is_published', 'category')


class CategoryAdmin(admin.ModelAdmin):
  list_display = ('id', 'title')
  list_display_links = ('id', 'title')
  search_fields = ('title',)


class LessonAdmin(admin.ModelAdmin):
  list_display = ('number', 'title', 'course', 'length')
  list_display_links = ('number', 'title')
  search_fields = ('title', 'content')
  list_editable = ('length',)

class CourseAdmin(admin.ModelAdmin):
  list_display = ('id', 'title')
  list_display_links = ('id', 'title')
  search_fields = ('title',)

admin.site.register(News, NewsAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Course, CourseAdmin)
admin.site.register(Lesson, LessonAdmin)