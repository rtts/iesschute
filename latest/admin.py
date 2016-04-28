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

@admin.register(Message)
class MessageAdmin(FunkySaveAdmin, admin.ModelAdmin):
    list_display = ['title', 'date', 'truncated_body']
    list_filter = ['date']

    def truncated_body(self, message):
        s = strip_tags(message.description)
        if len(s) > 250:
            s = s[:250] + '...'
        return mark_safe(s)
    truncated_body.short_description = 'inhoud'
