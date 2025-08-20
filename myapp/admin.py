from django.contrib import admin
from .models import *

# Register your models here.
class showState(admin.ModelAdmin):
    list_display=["name"]
admin.site.register(State,showState)

class showCity(admin.ModelAdmin):
    list_display=["state_id","name"]
admin.site.register(City,showCity)

class showUserTable(admin.ModelAdmin):
    list_display=["full_name","email","phone_number","password","user_photo","created_at","updated_at","city","state"]
admin.site.register(UserTable,showUserTable)

class showCategoryTable(admin.ModelAdmin):
    list_display=["name","description","created_at"]
admin.site.register(CategoryTable,showCategoryTable)

class showSubcategoryTable(admin.ModelAdmin):
    list_display=["category_id","name","description","created_at"]
admin.site.register(SubcategoryTable,showSubcategoryTable)

class showMedicineTable(admin.ModelAdmin):
    list_display=["subcategory_id","name","description","ingredients","price","medicine_photo","stock_quantity","made_to_order","created_at","sku","Tag","status"]
admin.site.register(MedicineTable,showMedicineTable)

class showMedicineImagesTable(admin.ModelAdmin):
    list_display=["medicine_id","image_url","uploaded_at"]
admin.site.register(MedicineImagesTable,showMedicineImagesTable)

class showInquiryTable(admin.ModelAdmin):
    list_display=["user","medicine","phone","number","societyname","landmark","street","city","pincode","quantity","status","message","created_at"]
admin.site.register(InquiryTable,showInquiryTable)

class showAppointmentTable(admin.ModelAdmin):
    list_display=["department","doctor","name","email","appointment_time","appointment_date"]
admin.site.register(AppointmentTable,showAppointmentTable)

class showEmailConfirmationLog(admin.ModelAdmin):
    list_display=["user_id","appointment_id","email","status","sent_at"]
admin.site.register(EmailConfirmationLog,showEmailConfirmationLog)

class showContact(admin.ModelAdmin):
    list_display=["name","email","phone","subject","message"]
admin.site.register(Contact,showContact)

class showconsultancy(admin.ModelAdmin):
    list_display=["name","email","departments","doctor"]
admin.site.register(consultancy,showconsultancy)

class showService(admin.ModelAdmin):
    list_display=["name","desc","services"]
admin.site.register(Service,showService)

class showDepartment(admin.ModelAdmin):
    list_display=["name","description","department"]
admin.site.register(Department,showDepartment)

class showDoctor(admin.ModelAdmin):
    list_display=["name","specialist","doctors","education","department","experience","certificate","practicearea","phone","email","desc"]
admin.site.register(Doctor,showDoctor)
