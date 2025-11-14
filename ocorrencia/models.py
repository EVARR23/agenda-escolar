from django.db import models

class Professor_Ausente(models.Model):
    data = models.DateField()

    class Meta:
        verbose_name = "Professor Ausente"
        verbose_name_plural = "Professor Ausente"

    def __str__(self):
        return self.data
