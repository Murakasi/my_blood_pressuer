from django.db import models
from django.utils.text import slugify
from django.core.exceptions import ValidationError
from django.utils import timezone
# Create your models here.
class TimeOfDay(models.Model):
    title = models.CharField(max_length=10, db_index=True, unique=True)
    slug = models.SlugField(unique=True ,null=False, blank=False)
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title.lower())
        super().save(*args, **kwargs)
        
    def __str__(self):
        return self.title
    
        
    class Meta:
        db_table = "timeofday"

class MyNote(models.Model):
    systolic_pressure = models.SmallIntegerField(db_index=True, verbose_name="систолічний тиск")
    diastolic_pressure = models.SmallIntegerField(db_index=True, verbose_name="діастолічний тиск")
    pulse_rate = models.SmallIntegerField(db_index=True, verbose_name="частота пульсу")
    time_of_day = models.ForeignKey(TimeOfDay, on_delete=models.CASCADE, related_name='notes', default=1)
    checkin_date = models.DateField(default=timezone.now, verbose_name="дата заміру")
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    
    def __str__(self):
        return f"BP => {self.systolic_pressure} / {self.diastolic_pressure} {self.pulse_rate} pr"
    
    def clean(self):
        if self.checkin_date > timezone.now().date():
            raise ValidationError("Дата заміру не може бути в майбутньому.")
        return super().clean()
    class Meta:
        db_table = "bpnotes"
    