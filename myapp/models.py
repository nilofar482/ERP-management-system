from django.db import models

# Create your models here.

class Usertype(models.Model):
    role=models.CharField(max_length=20)

    def __str__(self):
        return self.role

class Department(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField()   
    image=models.ImageField(upload_to='image/',null=True)

    def __str__(self):
        return self.name 

class Staff_user(models.Model):
    user_staff=models.ForeignKey(Usertype,on_delete=models.CASCADE,null=True)
    role_name=models.CharField(max_length=100,null=True)
    name=models.CharField(max_length=100,null=True)
    username=models.CharField(max_length=100,null=True)
    password=models.CharField(max_length=10,null=True)
    department=models.ForeignKey(Department,on_delete=models.CASCADE,null=True)
    specialization=models.CharField(max_length=200,null=True)
    department_name=models.CharField(max_length=100,null=True)
    
    def __str__(self):
        return self.name

class Patient(models.Model):
    date=models.DateField(null=True)
    name=models.CharField(max_length=100,null=True)
    age=models.IntegerField(null=True)
    address=models.TextField(null=True)
    place=models.CharField(max_length=100,null=True)
    fullanme=models.CharField(max_length=100,null=True)
    gender=models.CharField(max_length=20,null=True)
    phone=models.CharField(max_length=10,null=True)
    district=models.CharField(max_length=100,null=True)
    doctor=models.ForeignKey(Staff_user,on_delete=models.CASCADE,null=True)
    doctor_name = models.CharField(max_length=100, null=True) 
    consultation=models.IntegerField(null=True)
    registration=models.IntegerField(null=True)
    total=models.IntegerField(null=True)

    def __str__(self):
        return self.name

class DoctorProfile(models.Model):
    name=models.ForeignKey(Staff_user,on_delete=models.CASCADE,null=True)
    email=models.EmailField(null=True)
    phone=models.IntegerField(null=True)
    address=models.TextField(null=True)

class Consulted(models.Model):
    date=models.DateField(null=True)
    name=models.CharField(max_length=100,null=True)
    age=models.IntegerField(null=True)
    gender=models.CharField(max_length=20,null=True)
    phone=models.CharField(max_length=10,null=True)
    place=models.CharField(max_length=100,null=True)
    address=models.TextField(null=True)
    doctor=models.CharField(max_length=100,null=True)
    symptoms=models.TextField(null=True)
    diagonosis=models.CharField(max_length=1000,null=True)
    medicine=models.CharField(max_length=100,null=True)
    dosage=models.CharField(max_length=100,null=True)
    duration=models.CharField(max_length=100,null=True)

class Category(models.Model):
    type=models.CharField(max_length=100,null=True)    

    def __str__(self):
        return self.type

class Medicine(models.Model):
    name=models.CharField(max_length=100,null=True)
    category=models.ForeignKey(Category,on_delete=models.CASCADE,null=True)
    price=models.IntegerField(null=True)
    quantity=models.IntegerField(null=True) 


class Bill(models.Model):
    patient=models.ForeignKey(Consulted,on_delete=models.CASCADE,null=True)
    date=models.DateField(null=True)
    subtotal=models.IntegerField(null=True)
    
class Medicine_patient(models.Model):
    patient=models.ForeignKey(Consulted,on_delete=models.CASCADE,null=True)
    medicine=models.ForeignKey(Medicine,on_delete=models.CASCADE,null=True)
    quantity=models.IntegerField(null=True) 
    total=models.IntegerField(null=True) 
    bill = models.ForeignKey(Bill, on_delete=models.CASCADE, null=True, blank=True)
    
