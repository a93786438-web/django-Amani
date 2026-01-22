from django.db import models #هو المسئول عن تعرق قواعد البيانات
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator,MaxValueValidator


class Medicine(models.Model):
    name = models.CharField(max_length=100 ,unique=True )
    category = models.CharField(max_length=100)
    stock = models.IntegerField(default=0) 
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField()
    expiry_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.name

class Patient(models.Model):
    name = models.CharField(max_length=255)
    age = models.IntegerField(validators=[MinValueValidator(1),MaxValueValidator(200)])
    address = models.TextField()
    phone = models.CharField(max_length=15 ,unique=True)
    email = models.EmailField(blank=True, null=True ,unique=True)
    medicine = models.ManyToManyField(Medicine, through='PatientDrug', related_name='patients')
    def __str__(self):
        return self.name 


# الجدول الوسيط لإدارة العلاقة many-to-many بين المرضى والأدوية
class PatientDrug(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, verbose_name="Patient")
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE, verbose_name="Medicine")
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('stopped', 'Stopped'),
    ]

    frequency = models.CharField(max_length=100,blank=True, null=True)  # مثال: يحدد عدد مرات استخدام الدواء"مرتين يوميًا"
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='active')

    def __str__(self):
        return f"{self.patient.name} - {self.medicine.name} ({self.status})"





class Pharmacist(models.Model):
    full_name = models.CharField( max_length=100)
    license_number = models.CharField( max_length=50, unique=True)
    email = models.EmailField( unique=True)
    phone = models.CharField( max_length=20, blank=True, null=True)
    created_at = models.DateTimeField( auto_now_add=True)

    def str(self):
        return self.full_name





