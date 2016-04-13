from django.db import models
from django import forms
from ckeditor.fields import RichTextField

class Category(models.Model):
    name = models.CharField('naam', max_length=255)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'categorie'
        verbose_name_plural = 'categorieën'

class Work(models.Model):
    order = models.PositiveIntegerField('positie', default=0)
    title = models.CharField('titel', max_length=255)
    category = models.ForeignKey(Category, verbose_name='categorie')
    description = RichTextField('beschrijving', blank=True)
    date = models.DateField('datum', blank=True)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        super(Work, self).save(*args, **kwargs)
        order = 1
        for work in Work.objects.all():
            work.order = order
            super(Work, work).save()
            order += 1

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
        super(Photo, self).save(*args, **kwargs)
        order = 1
        for photo in self.work.photos.all():
            print('saving photo ' + str(photo.pk))
            photo.order = order
            super(Photo, photo).save()
            order += 1

    class Meta:
        ordering = ['order']
        verbose_name = 'foto'
        verbose_name_plural = 'foto’s'
