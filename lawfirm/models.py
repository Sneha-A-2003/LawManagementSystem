from django.utils import timezone
from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Advocate(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    contact = models.CharField(max_length=15)
    experience = models.PositiveIntegerField()
    specialization = models.CharField(max_length=100)
    image = models.ImageField(upload_to='advocates/', blank=True, null=True)

    def __str__(self):
        return self.name

class AlltypeCases(models.Model):
    case_title = models.CharField(max_length=100)
    case_description = models.TextField()
    case_image = models.ImageField(upload_to='cases/', null=True, blank=True)

    def __str__(self):
        return self.case_title

case_types=[
    ('criminal','CRIMINAL'),
    ('civil','CIVIL'),
    ('family','FAMILY'),
    ('environmental','ENVIRONMENTAL'),
    ('labour','LABOUR'),
    ('property','PROPERTY'),
    ('tax','TAX'),
    ('others','OTHERS')
]

class enquiry(models.Model):
    name=models.CharField(max_length=100)
    phone=models.IntegerField()
    email=models.EmailField()
    address=models.CharField(max_length=100)
    case_type=models.CharField(max_length=100,choices=case_types)
    description=models.CharField(max_length=100)
    document=models.ImageField(upload_to='documents/', null=True, blank=True)
    def __str__(self):
        return self.name

name_of_the_courts=[
       ("Supreme Court of India", "Supreme Court of India"),
    ("Delhi High Court", "Delhi High Court"),
    ("Bombay High Court", "Bombay High Court"),
    ("Madras High Court", "Madras High Court"),
    ("Calcutta High Court", "Calcutta High Court"),
    ("District Court", "District Court"),
    ("Sessions Court", "Sessions Court"),
    ("Family Court", "Family Court"),
    ("Consumer Court", "Consumer Court"),
    ("Labour Court", "Labour Court"),
    ("CBI Special Court", "CBI Special Court"),
    ("NDPS Court", "NDPS Court"),
    ("Motor Accident Claims Tribunal (MACT)", "MACT"),
    ("National Company Law Tribunal (NCLT)", "NCLT"),
    ("Income Tax Appellate Tribunal (ITAT)", "ITAT"),
    ("Debt Recovery Tribunal (DRT)", "DRT"),
    ("National Green Tribunal (NGT)", "NGT"),
    ("Central Administrative Tribunal (CAT)", "CAT"),
]

    
class Appointment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    email=models.EmailField()
    phone=models.BigIntegerField()
    address=models.CharField(max_length=100)
    advocate = models.ForeignKey(Advocate, on_delete=models.CASCADE, related_name='appointments')
    case_type = models.ForeignKey(AlltypeCases, on_delete=models.CASCADE, related_name='appointments')
    description=models.CharField(max_length=100)
    case_doc=models.ImageField(upload_to='userimg/',blank=True,null=True)
    no_of_hearings=models.IntegerField()
    court_name=models.CharField(max_length=100,choices=name_of_the_courts) 
    fee=models.BigIntegerField()
    booked_on = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.case_type