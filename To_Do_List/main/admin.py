from django.contrib import admin
from .models import Category, Product

@admin .register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug') # те параметры, которые есть в models которые будут отображаться в админке
    prepopulated_fields = {'slug': ('name',)} # автоматически заполняем slug переменной name, в удобном для sug формате

@admin .register(Product) #декоратор
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price','available', 'created', 'updated')
    list_filter = ('available','created','updated', 'category') # фильтровать в админке по выбраным категориям
    list_editable = ('available','price',) # изменяемы данные в админке
    prepopulated_fields = {'slug': ('name',)}


