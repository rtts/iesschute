from django.db import models
from django.utils.translation import ugettext_lazy as _
from django.utils.text import slugify
from django.core.urlresolvers import reverse
from ckeditor.fields import RichTextField

class Page(models.Model):
    slug = models.SlugField(unique=True, blank=True, editable=False)
    name = models.CharField(_('name'), blank=True, max_length=255)
    content = RichTextField(_('content'), blank=True)
    image = models.ImageField(_('image'), blank=True)

    def __str__(self):
        if self.slug:
            return self.name
        else:
            return 'Homepage'

    def get_absolute_url(self):
        if self.slug:
            return reverse('page', args=[self.slug])
        else:
            return reverse('homepage')

    def save(self, *args, **kwargs):
        self.slug = slugify(self.name)
        super(Page, self).save(*args, **kwargs)

    class Meta:
        ordering = ['name']
        verbose_name = _('Page')
        verbose_name_plural = _('Pages')
