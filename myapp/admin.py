from django.contrib import admin
from.models import *
# Register your models here.

admin.site.register(Usertype)
# class Admintable(admin.ModelAdmin):
#     list_display=('user','role')
# admin.site.register(User_admin)
admin.site.register(Department)
admin.site.register(Staff_user)
class Staffs(admin.ModelAdmin):
    list_display=('user_staff','name')
# admin.site.register(Doctors)
admin.site.register(Patient)
class PatienList(admin.ModelAdmin):
    list_display=('name','age','address','place','fullname','gender','phone','district','doctor','consultaion','registration','total')

admin.site.register(DoctorProfile)
admin.site.register(Consulted)
admin.site.register(Category)
admin.site.register(Medicine)
admin.site.register(Bill)
admin.site.register(Medicine_patient)
