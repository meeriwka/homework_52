from django.db import models

STATUS_CHOICES = [('new', 'Новая'), ('in_progress', 'В процессе'), ('done', 'Сделано')]

class Task(models.Model):
    description = models.TextField(null=False,
                                   blank=False,
                                   verbose_name='Описание')
    full_description = models.TextField(null=True,
                                        blank=True,
                                        verbose_name='Подробное описание')
    status = models.CharField(max_length=30,
                              null=False,
                              blank=False,
                              verbose_name='Статус',
                              choices=STATUS_CHOICES,
                              default='new')
    deadline = models.TextField(verbose_name='Дедлайн',
                                default=None)


    def __str__(self):
        return f'{self.pk} - {self.description} - {self.deadline} - {self.status}'

