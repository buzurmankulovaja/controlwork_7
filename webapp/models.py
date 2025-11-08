from django.db import models

status_choices = [
    ("active", "Active"),
    ("blocked", "Blocked"),
]
class Guestbook(models.Model):
    author_name = models.CharField(max_length=100, verbose_name="Имя автора", blank=False)
    author_email = models.EmailField(verbose_name="Email автора", blank=False)
    text = models.TextField(verbose_name="Текст записи", blank=False)

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')



    status = models.CharField(
        max_length=10,
        choices=status_choices,
        default="active",
        verbose_name="Статус"
    )

    def __str__(self):
        return f'{self.id}- {self.author_name}'
