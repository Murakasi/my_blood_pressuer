from django.db import models

# Create your models here.

class MyNote(models.Model):
    systolic_pressure = models.SmallIntegerField(db_index=True, verbose_name="систолічний тиск")
    diastolic_pressure = models.SmallIntegerField(db_index=True, verbose_name="діастолічний тиск")
    pulse_rate = models.SmallIntegerField(db_index=True, verbose_name="частота пульсу")
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    
    def __str__(self):
        return f"BP => {self.systolic_pressure} / {self.diastolic_pressure} {self.pulse_rate} pr"
    
    class Meta:
        db_table = "bpnotes"
    