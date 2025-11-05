from django.db import models

STATUS_CHOICES = [('new', 'Новая'), ('in_progress', 'В процессе'), ('done', 'Сделано')]

class Task(models.Model):
    description = models.TextField(null=False, blank=False, verbose_name='Описание')
    status = models.CharField(max_length=30,null=False, blank=False, verbose_name='Статус', default='new')
    deadline = models.TextField(verbose_name='Дедлайн', choices=STATUS_CHOICES, default=None)


    def __str__(self):
        return f'{self.pk} - {self.description} - {self.deadline} - {self.status}'

