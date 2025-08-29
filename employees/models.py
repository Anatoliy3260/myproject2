from django.db import models
from django.contrib.auth.models import User
from ckeditor.fields import RichTextField

class Gender(models.TextChoices):
    MALE = "M", "Мужской"
    FEMALE = "F", "Женский"
    OTHER = "O", "Другой"

class Skill(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название навыка")
    description = models.TextField(blank=True, verbose_name="Описание навыка")

    class Meta:
        verbose_name = "Навык"
        verbose_name_plural = "Навыки"

    def __str__(self):
        return self.name

class EmployeeSkill(models.Model):
    employee = models.ForeignKey(
        "EmployeeProfile", on_delete=models.CASCADE, verbose_name="Сотрудник"
    )
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE, verbose_name="Навык")
    proficiency_level = models.IntegerField(
        choices=[(i, str(i)) for i in range(1, 11)],
        verbose_name="Уровень владения",
    )

    class Meta:
        verbose_name = "Навык сотрудника"
        verbose_name_plural = "Навыки сотрудников"
        unique_together = ("employee", "skill")

    def __str__(self):
        return f"{self.employee.user.get_full_name()} - {self.skill.name} ({self.proficiency_level})"

class EmployeeProfile(models.Model):
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, verbose_name="Пользователь"
    )
    gender = models.CharField(
        max_length=1,
        choices=Gender.choices,
        verbose_name="Пол",
    )
    middle_name = models.CharField(
        max_length=150, blank=True, verbose_name="Отчество"
    )
    description = RichTextField(verbose_name="Описание")
    skills = models.ManyToManyField(
        Skill,
        through=EmployeeSkill,
        verbose_name="Навыки",
        related_name="employees",
    )

    class Meta:
        verbose_name = "Профиль сотрудника"
        verbose_name_plural = "Профили сотрудников"

    def __str__(self):
        return f"{self.user.get_full_name()}"

    def get_full_name(self):
        parts = [self.user.last_name, self.user.first_name]
        if self.middle_name:
            parts.append(self.middle_name)
        return " ".join(parts)