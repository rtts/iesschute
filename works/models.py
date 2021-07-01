from django.db import models
from django import forms
from django.urls import reverse
from ckeditor.fields import RichTextField

class Category(models.Model):
    order = models.PositiveIntegerField('positie', default=0)
    name = models.SlugField('naam in de URL', unique=True)
    title = models.CharField('naam op de pagina', max_length=255)
    image = models.ImageField('afbeelding', blank=True, help_text='Deze afbeelding verschijnt in het overzicht van de categorieën')
    description = RichTextField('beschrijving', blank=True)

    def __str__(self):
        return self.title

    # Return the category index
    def get_absolute_url(self):
        return reverse('works_index')

    def save(self, *args, **kwargs):
        reorder(self, Category.objects.all(), self.pk is None)
        super(Category, self).save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        reorder(self, Category.objects.all(), True)
        super(Category, self).delete(*args, **kwargs)

    class Meta:
        ordering = ['order']
        verbose_name = 'categorie'
        verbose_name_plural = 'categorieën'

class Work(models.Model):
    order = models.PositiveIntegerField('positie', default=0)
    category = models.ForeignKey(Category, verbose_name='categorie', related_name='works', on_delete=models.CASCADE)
    title = models.CharField('titel', max_length=255)
    image = models.ImageField('afbeelding')
    description = RichTextField('beschrijving', blank=True)
    date = models.DateField('datum', blank=True, null=True)

    def __str__(self):
        return self.title

    # Returns the category page
    def get_absolute_url(self):
        return reverse('category', args=[self.category.name])

    def save(self, *args, **kwargs):
        reorder(self, self.category.works.all(), self.pk is None)
        super(Work, self).save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        reorder(self, self.category.works.all(), True)
        super(Work, self).delete(*args, **kwargs)

    class Meta:
        ordering = ['order']
        verbose_name = 'werk'
        verbose_name_plural = 'werken'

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
