from django.db import models
from django.core.urlresolvers import reverse
from django.utils.text import slugify
from ckeditor.fields import RichTextField

class Project(models.Model):
    order = models.PositiveIntegerField('positie', default=0)
    slug = models.SlugField(unique=True, blank=True, editable=False)
    title = models.CharField('Naam', blank=True, max_length=255)
    description = RichTextField('Beschrijving', blank=True)
    image = models.ImageField('Afbeelding', blank=True)
    iframe = models.URLField('Externe webpagina', help_text='Wanneer je hier een URL opgeeft, laat de projectpagina de inhoud van deze URL zien', blank=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('projects_index')

    def save(self, *args, **kwargs):
        self.slug = slugify(self.title)
        reorder(self, Project.objects.all(), self.pk is None)
        super(Project, self).save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        reorder(self, Project.objects.all(), True)
        super(Project, self).delete(*args, **kwargs)

    class Meta:
        ordering = ['order']
        verbose_name_plural = 'projecten'

def reorder(instance, queryset, new_object_or_deleted):
    orderfield = instance.__class__._meta.ordering[0]
    if queryset and new_object_or_deleted:
        lastplace = getattr(queryset.last(), orderfield) + 1
        setattr(instance, orderfield, lastplace)
    instance_order = getattr(instance, orderfield)
    counter = 1
    inserted = False
    for obj in queryset.exclude(pk=instance.pk):
        current_order = getattr(obj, orderfield)
        if current_order >= instance_order and not inserted:
            setattr(instance, orderfield, counter)
            inserted = True
            counter += 1
        if current_order != counter:
            setattr(obj, orderfield, counter)
            super(obj.__class__, obj).save()
        counter += 1
    if not inserted:
        setattr(instance, orderfield, counter)
