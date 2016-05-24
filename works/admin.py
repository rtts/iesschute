from django import forms
from django.db import models
from django.contrib import admin
from django.shortcuts import redirect
from django.utils.html import strip_tags
from django.utils.safestring import mark_safe
from .models import *

class FunkySaveAdmin(object):
    '''
    Redirects to admin when clicking the first save button,
    redirects to new object on site when clicking the second
    '''
    def response_add(self, request, obj, post_url_continue=None):
        if '_save' in request.POST:
            return redirect(obj.get_absolute_url())
        else:
            return super(FunkySaveAdmin, self).response_add(request, obj, post_url_continue)

    def response_change(self, request, obj):
        if '_save' in request.POST:
            return redirect(obj.get_absolute_url())
        else:
            return super(FunkySaveAdmin, self).response_change(request, obj)

@admin.register(Work)
class WorkAdmin(FunkySaveAdmin, admin.ModelAdmin):
    exclude = ['order']
    list_display = ['order', 'title', 'category', 'truncated_description', 'date']
    list_display_links = ['title']
    list_filter = ['category', 'date']
    list_editable = ['order']
    formfield_overrides = {
        models.PositiveIntegerField: {'widget': forms.NumberInput},
    }

    def add_view(self, request, *args, extra_context={}, **kwargs):
        extra_context['addmoreworks'] = True
        return super(WorkAdmin, self).add_view(request, *args, extra_context=extra_context, **kwargs)
    def change_view(self, request, *args, extra_context={}, **kwargs):
        extra_context['addmoreworks'] = True
        return super(WorkAdmin, self).change_view(request, *args, extra_context=extra_context, **kwargs)

    def truncated_description(self, work):
        s = strip_tags(work.description)
        if len(s) > 250:
            s = s[:250] + '...'
        return mark_safe(s)
    
    truncated_description.short_description = 'beschrijving'

@admin.register(Category)
class CategoryAdmin(FunkySaveAdmin, admin.ModelAdmin):
    list_display = ['name', 'title']
