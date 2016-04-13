from django import forms
from django.db import models
from django.contrib import admin
from django.utils.html import strip_tags
from django.utils.safestring import mark_safe
from .models import *

class InlinePhoto(admin.TabularInline):
    model = Photo
    fields = ['order', 'file', 'image_tag']
    readonly_fields = ['image_tag']
    extra = 1

    def image_tag(self, img):
        return mark_safe('<img height="100" src="{}">'.format(img.file.url))
    image_tag.short_description = 'huidige afbeelding'

@admin.register(Work)
class WorkAdmin(admin.ModelAdmin):
    inlines = [InlinePhoto]
    list_display = ['order', 'title', 'truncated_description', 'date']
    list_display_links = ['title']
    list_editable = ['order']
    formfield_overrides = {
        models.PositiveIntegerField: {'widget': forms.NumberInput},
    }
    save_on_top = True

    def truncated_description(self, work):
        s = strip_tags(work.description)
        if len(s) > 250:
            s = s[:250] + '...'
        return mark_safe(s)
    truncated_description.short_description = 'beschrijving'

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']
