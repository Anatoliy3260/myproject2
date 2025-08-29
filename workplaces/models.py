from django.db import models
from employees.models import EmployeeProfile

class Workplace(models.Model):
    desk_number = models.CharField(
        max_length=50, unique=True, verbose_name="Номер стола"
    )
    description = models.TextField(blank=True, verbose_name="Дополнительная информация")
    employee = models.OneToOneField(
        EmployeeProfile,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Сотрудник",
        related_name="workplace",
    )

    class Meta:
        verbose_name = "Рабочее место"
        verbose_name_plural = "Рабочие места"

    def __str__(self):
        if self.employee:
            return f"Стол {self.desk_number} - {self.employee.get_full_name()}"
        return f"Стол {self.desk_number} (свободен)"