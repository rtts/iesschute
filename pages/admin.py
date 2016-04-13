from django.contrib import admin
from django.shortcuts import redirect
from django.forms import ModelForm
from django.utils.html import strip_tags
from django.utils.safestring import mark_safe
from .models import *

class FunkySaveAdmin(object):
    '''
    Redirects to the object on site when clicking the save button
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

    save_on_top = True
    show_save_and_add_another = False

class HomepageForm(ModelForm):
    class Meta:
        model = Page
        fields = ['content', 'image']

@admin.register(Page)
class PageAdmin(FunkySaveAdmin, admin.ModelAdmin):
    save_on_top = False
    list_display = ['name', 'truncated_content']
    def get_form(self, request, page=None, **kwargs):
        if page and page.name == '':
            kwargs['form'] = HomepageForm
        return super(PageAdmin, self).get_form(request, page, **kwargs)

    def truncated_content(self, page):
        s = strip_tags(page.content)
        if len(s) > 250:
            s = s[:250] + '...'
        return mark_safe(s)
    truncated_content.short_description = 'inhoud'
