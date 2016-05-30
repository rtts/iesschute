from django.db import models
from django.core.urlresolvers import reverse
from ckeditor.fields import RichTextField
from datetime import date

class Message(models.Model):
    title = models.CharField('titel', max_length=255)
    date = models.DateField('datum', default=date.today)
    image = models.ImageField('afbeelding', blank=True)
    file = models.FileField('ander bestandstype (bijv. PDF)', blank=True)
    body = RichTextField('inhoud', blank=True)

    def get_absolute_url(self):
        return reverse('latest')

    class Meta:
        ordering = ['-date']
        verbose_name = 'bericht'
        verbose_name_plural = 'berichten'
