from rest_framework import serializers
from .models import *


class Descripserializer(serializers.ModelSerializer):
    class Meta:
        model=Department
        fields='__all__'        

class serializer_staff(serializers.ModelSerializer):
    user_staff_name = serializers.CharField(source='user_staff.role', read_only=True)
    class Meta:
        model=Staff_user 
        fields='__all__'      
        
class Patient_serializer(serializers.ModelSerializer):
    doctor=serializer_staff()
    class Meta:
        model=Patient
        fields='__all__'         
    
# class Doctor_serializer(serializers.ModelSerializer):
#     class Meta:
#         model=Doctors
#         fields='__all__'    

class profile_serializer(serializers.ModelSerializer):
    class Meta:
        model=DoctorProfile
        fields='__all__'

class consult_serializer(serializers.ModelSerializer):
    class Meta:
        model=Consulted
        fields='__all__'        

class usertype_serializer(serializers.ModelSerializer):
    class Meta:
        model=Usertype
        fields='__all__'        

class medicine_serializer(serializers.ModelSerializer):
    category_name = serializers.CharField(
        source='category.type',
        read_only=True
    )
    class Meta:
        model=Medicine
        fields='__all__'        

class cat_serializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields='__all__'

class Billmedicine(serializers.ModelSerializer):
    medicine = serializers.CharField(source="medicine.name")

    class Meta:
        model = Medicine_patient
        fields = '__all__'

class Billdata(serializers.ModelSerializer):
    patient = consult_serializer() 
    medicines = Billmedicine(source="medicine_patient_set", many=True)

    class Meta:
        model = Bill
        fields = ["id", "date", "patient", "medicines", "subtotal"]
