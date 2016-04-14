from django.db import models
from django import forms
from django.core.urlresolvers import reverse
from ckeditor.fields import RichTextField

class Category(models.Model):
    name = models.SlugField('naam')

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('category', args=[self.name])

    class Meta:
        verbose_name = 'categorie'
        verbose_name_plural = 'categorieën'

class Work(models.Model):
    order = models.PositiveIntegerField('positie', default=0)
    title = models.CharField('titel', max_length=255)
    category = models.ForeignKey(Category, verbose_name='categorie', related_name='works')
    description = RichTextField('beschrijving', blank=True)
    date = models.DateField('datum', blank=True, null=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('work', args=[self.order])

    def save(self, *args, **kwargs):
        reorder(self, Work.objects.all(), self.pk is None)
        super(Work, self).save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        reorder(self, Work.objects.all(), True)
        super(Work, self).delete(*args, **kwargs)

    class Meta:
        ordering = ['order']
        verbose_name = 'werk'
        verbose_name_plural = 'werken'

class Photo(models.Model):
    order = models.PositiveIntegerField('positie', default=0)
    work = models.ForeignKey(Work, related_name='photos')
    file = models.ImageField('bestand')

    def __str__(self):
        return ''

    def save(self, *args, **kwargs):
        reorder(self, self.work.photos.all(), self.pk is None)
        super(Photo, self).save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        reorder(self, self.work.photos.all(), True)
        super(Photo, self).delete(*args, **kwargs)

    class Meta:
        ordering = ['order']
        verbose_name = 'foto'
        verbose_name_plural = 'foto’s'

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
