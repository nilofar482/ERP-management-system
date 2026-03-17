from django.shortcuts import render
from.models import *
from.forms import Adminform

# Create your views here.

def home(request):
    return render(request,'home.html')

from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status

@api_view(['POST'])
def login_user(request):
    username = request.data.get('username')
    password = request.data.get('password')
    
    staff = Staff_user.objects.get(username=username)
    if staff.password == password:
        if staff.user_staff is not None:
            role=staff.user_staff.role
            user_id=staff.id
            dict_role={
                "role": role,
                "user_id": user_id
                }
            return Response(dict_role,status=status.HTTP_201_CREATED)
        
        return Response(status=status.HTTP_400_BAD_REQUEST)
        

from .serializers import Descripserializer

@api_view(['GET'])
def department(request):
    department_data = Department.objects.all()
    serializer = Descripserializer(department_data, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def select_doctor(request,id):
    doctors = Staff_user.objects.filter(user_staff__role='Doctor')
    doctors = doctors.filter(department=id)
    serializer = serializer_staff(doctors, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def update_department(request):
    department=request.data.get('department')
    description=request.data.get('description')
    image = request.FILES.get('image') 

    ob=Department()
    ob.name=department
    ob.description=description
    ob.image=image
    ob.save()
    if ob.save:
        return Response(status=status.HTTP_201_CREATED)
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def delete_department(request,id):
    try:
        delete_data=Department.objects.get(pk=id)
        delete_data.delete()
        return Response(status=status.HTTP_201_CREATED)
    except:
        return Response(status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['POST'])
def Staf_profile(request):
    name = request.data.get('name')
    role_type = request.data.get('user_staff')
    username = request.data.get('username')
    password = request.data.get('password')
    department = request.data.get('department')
    specialization = request.data.get('specialization')

    role_obj = Usertype.objects.get(role=role_type)

    ob = Staff_user()
    ob.name = name
    ob.user_staff = role_obj
    ob.username = username
    ob.password = password

    if role_type == "Doctor":
        department_obj = Department.objects.get(pk=department)
        ob.department = department_obj
        ob.specialization = specialization
        ob.department_name = department_obj.name

    ob.save()
    return Response(status=status.HTTP_201_CREATED)


from .serializers import serializer_staff
    
@api_view(['GET'])
def user_profile(request):
    profile_data = Staff_user.objects.all()
    serializer = serializer_staff(profile_data, many=True)
    return Response(serializer.data)    

import datetime
@api_view(['POST'])
def patient_reg(request):
    name=request.data.get('name')
    age=request.data.get('age')
    address=request.data.get('address')
    place=request.data.get('place')
    fullname=request.data.get('fullname')
    gender=request.data.get('gender')
    phone=request.data.get('phone')
    district=request.data.get('district')
    doctor=request.data.get('doctor')
    consultation=request.data.get('consultation')
    register=request.data.get('registration')
    date=datetime.datetime.now()
    print(date)

    doctor_id = Staff_user.objects.get(id=doctor)
    total_amount=int(consultation)+int(register)


    ob=Patient()
    ob.name=name
    ob.age=age
    ob.date=date
    ob.address=address
    ob.place=place
    ob.fullanme=fullname
    ob.gender=gender
    ob.phone=phone
    ob.district=district
    ob.doctor=doctor_id
    ob.doctor_name=doctor_id
    ob.consultation=consultation
    ob.registration=register
    ob.total=total_amount
    ob.save()
    if ob.save:
        return Response(status=status.HTTP_201_CREATED)
    return Response(status=status.HTTP_400_BAD_REQUEST)

from .serializers import Patient_serializer

@api_view(['GET'])
def patient_details(request):
    patient_data=Patient.objects.all()
    serializer=Patient_serializer(patient_data,many=True)
    return Response(serializer.data)

@api_view(['POST'])
def delete_patient(request,id):
    try:
        delete_data=Consulted.objects.get(pk=id)
        delete_data.delete()
        return Response(status=status.HTTP_201_CREATED)
    except:
        return Response(status=status.HTTP_400_BAD_REQUEST)    

@api_view(['GET'])
def doctor_details(request):
    doctor_data = Staff_user.objects.filter(user_staff__role='Doctor')
    serializer = serializer_staff(doctor_data, many=True)
    return Response(serializer.data)

# @api_view(['POST'])
# def update_doctor(request):
#     name = request.data.get('name')
#     department = request.data.get('department')
#     specialization = request.data.get('specialization')
#     doctor = request.data.get('doctor')

#     doctor_obj = Staff_user.objects.get(pk=doctor)
#     department_id = Department.objects.get(pk=department)

#     doctor_obj.name = name
#     doctor_obj.department = department_id
#     doctor_obj.specialization = specialization
#     doctor_obj.department_name = department_id.name
#     doctor_obj.save()
#     return Response(status=status.HTTP_201_CREATED)

@api_view(['GET'])
def Staff_profile(request):
    staff_details=Staff_user.objects.all()
    serializer=serializer_staff(staff_details,many=True)
    return Response(serializer.data)


@api_view(['GET'])
def Doctor(request,id):
    user_id = Staff_user.objects.get(pk=id)
    patient_details = Patient.objects.filter(doctor=user_id)
    serializer = Patient_serializer(patient_details, many=True)
    return Response(serializer.data)



@api_view(['POST'])
def delete_doctor(request,id):
    try:
        delete_data=Staff_user.objects.get(pk=id)
        delete_data.delete()
        return Response(status=status.HTTP_201_CREATED)
    except:
        return Response(status=status.HTTP_400_BAD_REQUEST) 
   
# from.serializers import profile_serializer   
@api_view(['GET'])
def doctor_profile(request, id):
    doctor = Staff_user.objects.get(pk=id)

    profile_data = {
        "name": doctor.name,
        "department": doctor.department.name,
        "specialization": doctor.specialization,
        "password": doctor.password, 
        "username":doctor.username
    }

    return Response(profile_data)

@api_view(['GET'])
def Staff_details(request):
    staff_details=Staff_user.objects.all()
    serializer=serializer_staff(staff_details,many=True)
    return Response(serializer.data)    


# @api_view(['POST'])
# def consult(request, id):
#     try:
#         consult_obj = Patient.objects.get(pk=id)
#         ob = Consulted()
#         ob.name=consult_obj.name
#         ob.date=consult_obj.date
#         ob.Patient_id=consult_obj.id
#         ob.age=consult_obj.age
#         ob.gender=consult_obj.gender
#         ob.phone=consult_obj.phone
#         ob.place=consult_obj.place
#         ob.address=consult_obj.address
#         ob.doctor=consult_obj.doctor.name
#         ob.total=consult_obj.total
#         ob.save()
#         consult_obj.delete()
#         return Response(status=status.HTTP_201_CREATED)

#     except:
#         return Response(status=status.HTTP_404_NOT_FOUND)
    
from.serializers import consult_serializer   

@api_view(['GET'])
def consulted_patient(request,id):
    doctor = Staff_user.objects.get(pk=id)
    consulted_details = Consulted.objects.filter(doctor=doctor.name)
    serializer = consult_serializer(consulted_details, many=True)
    return Response(serializer.data)


from.serializers import usertype_serializer
@api_view(['GET'])
def usertype(request):
    usertype=Usertype.objects.all()
    serializer=usertype_serializer(usertype,many=True)
    return Response(serializer.data)

from.serializers import cat_serializer
@api_view(['GET'])
def category(request):
    usertype=Category.objects.all()
    serializer=cat_serializer(usertype,many=True)
    return Response(serializer.data)

from.serializers import medicine_serializer
@api_view(['GET'])
def medicine(request):
    medicine=Medicine.objects.all()
    serializer=medicine_serializer(medicine,many=True)
    return Response(serializer.data)

@api_view(['POST'])
def medicine_update(request):
    name=request.data.get("name")
    category=request.data.get("category")
    price=request.data.get("price")
    quantity=request.data.get("quantity")

    category_id = Category.objects.get(id=category)

    medicine_ob=Medicine()
    medicine_ob.name=name
    medicine_ob.category=category_id
    medicine_ob.price=price
    medicine_ob.quantity=quantity
    medicine_ob.save()
    return Response(status=status.HTTP_201_CREATED)

import datetime
@api_view(['POST'])
def Search_patient(request):
    search_patient = request.data.get("patient")
    consult_patient = Consulted.objects.filter(name__icontains=search_patient)
    serializer = consult_serializer(consult_patient, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def search_medicine(request):
    search_medicine = request.data.get("medicine")
    medicine = Medicine.objects.filter(name__icontains=search_medicine)
    serializer = medicine_serializer(medicine, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def calculate_bill(request, id):
    quantity = int(request.data.get("quantity"))
    medicine = Medicine.objects.get(id=id)
    patient_id = request.data.get("patient_id")
    print(patient_id)
    patient = Consulted.objects.get(id=patient_id)
    print(patient)
    total = medicine.price * quantity
    # quantity_med=medicine.quantity
    # up_quantity=quantity_med-quantity
    

    medicines_P = Medicine_patient()
    medicines_P.quantity=quantity
    medicines_P.total = total
    medicines_P.patient=patient
    medicines_P.medicine=medicine
    medicines_P.save()
    medicines = Medicine_patient.objects.filter(patient=patient)
    subtotal = 0
    for i in medicines:
            subtotal += i.total
    print(subtotal)       

    medicine.quantity -= quantity
    medicine.save()
    data = {
        "name": medicine.name,
        "quantity": quantity,
        "price": medicine.price,
        "total": total,
        "subtotal": subtotal
    }
    return Response(data)

import datetime
@api_view(['POST'])
def create_bill(request):
    search_patient = request.data.get("patient")
    consult_patient = Consulted.objects.get(name__icontains=search_patient)
    medicines = Medicine_patient.objects.filter(patient=consult_patient)

    subtotal = 0
    for i in medicines:
        i.total = i.quantity * i.medicine.price
        subtotal += i.total
        i.save()

    bill = Bill()
    bill.patient = consult_patient
    bill.date = datetime.datetime.now()
    bill.subtotal = subtotal
    bill.save()

    for i in medicines:
        i.bill = bill
        i.save()
    consult_patient.delete()    

    return Response(status=status.HTTP_201_CREATED)



from .serializers import Billdata
@api_view(['GET'])
def bill_data(request):
    bills = Bill.objects.all()
    serializer = Billdata(bills, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def prescription(request,id):
    patient = Patient.objects.get(pk=id)
    datenow=datetime.date.today()

    patient_data = {
        "name": patient.name,
        "age": patient.age,
        "doctor": patient.doctor.name,
        "date":datenow, 
    }
    print(patient_data)

    return Response(patient_data)
from datetime import date
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Patient, Consulted

@api_view(['POST'])
def consulted(request, id):
    try:
        patient_obj = Patient.objects.get(pk=id)

        consult = Consulted()
        consult.name = patient_obj.name
        consult.age = patient_obj.age
        consult.gender = patient_obj.gender
        consult.date = patient_obj.date if patient_obj.date else date.today()
        consult.phone = patient_obj.phone
        consult.place = patient_obj.place
        consult.address = patient_obj.address
        consult.doctor = patient_obj.doctor.name 

        consult.symptoms = request.data.get("symptoms")
        consult.diagonosis = request.data.get("diagonosis")
        consult.medicine = request.data.get("medicine")
        consult.dosage = request.data.get("dosage")
        consult.duration = request.data.get("duration")

        consult.save()
        patient_obj.delete()

        return Response(status=status.HTTP_201_CREATED)

    except:
        return Response(status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def Search_history(request):
    search_patient = request.data.get("history")
    consult_patient = Consulted.objects.filter(phone__icontains=search_patient)
    print(consult_patient)
    serializer = consult_serializer(consult_patient, many=True)
    return Response(serializer.data)    

@api_view(['GET', 'POST'])
def update(request, id):
    medicine = Medicine.objects.get(pk=id)

    if request.method == 'GET':
        return Response({
            "name": medicine.name,
            "category": medicine.category.id,
            "price": medicine.price,
            "quantity": medicine.quantity
        })

    if request.method == 'POST':
        medicine.quantity = request.data.get('quantity')
        medicine.save()

        return Response({"message": "quantity updated successfully"})

from django.contrib.auth import logout


