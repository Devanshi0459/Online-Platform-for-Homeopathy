from django.db import models
from django.utils.safestring import mark_safe

# Create your models here.
categorylist=[
    ("Chronic","Chronic"),
    ("Acute","Acute")
]

quantitylist=[
    ("1","1"),
    ("2", "2"),
    ("3", "3"),
    ("4", "4"),
    ("5", "5"),
    ("6", "6"),
    ("7", "7"),
    ("8", "8"),
    ("9", "9"),
    ("10", "10"),
    ("11", "11"),
    ("12", "12"),
    ("13", "13"),
    ("14", "14"),
    ("15", "15"),
    ("16", "16"),
    ("17", "17"),
    ("18", "18"),
    ("19", "19"),
    ("20", "20")
]

statuslist=[
    ("Pending","Pending"),
    ("In Progress","In Progress"),
    ("Completed","Completed")
]

appointmentstatuslist=[
    ("Pending","Pending"),
    ("Confirmed","Confirmed"),
    ("Cancelled","Cancelled")
]

emailstatuslist=[
    ("Sent","Sent"),
    ("Failed","Failed")

]
departmentlist=[
    ("Dental Care","Dental Care"),
    ("Cardiolody","Cardiolody"),
    ("Neurology","Neurology"),
    ("Orthopedics","Orthopedics"),
    ("Medicine","Medicine")

]
doctorlist=[
    ("Dr.James Adult","Dr.James Adult"),
    ("Dr.James Alison","Dr.James Alison"),
    ("Dr.Peter Adlock","Dr.Peter Adlock"),
    ("Dr.Jelin Alis","Dr.Jelin Alis"),
    ("Dr.Josh Taylor","Dr.Josh Taylor"),
    ("Dr.Steven Smith","Dr.Steven Smith")
]
productstatuslist=[
    ("Available","Available"),
    ("Unavailable","Unavailable"),

    ]


# Create your models here.
class State(models.Model):
    name=models.CharField(max_length=100)

    def __str__(self):
        return self.name

class City(models.Model):
    state_id=models.ForeignKey(State, on_delete=models.CASCADE)
    name=models.CharField(max_length=100)

    def __str__(self):
        return self.name

class UserTable(models.Model):
    full_name=models.CharField(max_length=60)
    email=models.EmailField()
    phone_number=models.BigIntegerField(null=True)
    password=models.CharField (max_length=60)
    user_dp=models.ImageField(upload_to='photos')
    created_at=models.DateTimeField(auto_now=True)
    updated_at=models.DateTimeField(auto_now=True)
    city=models.CharField(max_length=60,default=0)
    state=models.CharField(max_length=60,default=0)

    def __str__(self):
        return self.full_name

    def user_photo(self):
        return mark_safe('<img src="{}" width="100"/>'.format(self.user_dp.url))

    user_photo.allow_tags = True

class CategoryTable(models.Model):
    name=models.CharField(max_length=40, choices=categorylist)
    description=models.TextField()
    created_at=models.DateTimeField()

    def __str__(self):
        return self.name

class SubcategoryTable(models.Model):
    category_id=models.ForeignKey(CategoryTable, on_delete=models.CASCADE,default=0)
    name=models.CharField(max_length=90)
    description=models.TextField()
    created_at = models.DateTimeField()

    def __str__(self):
        return self.name

class MedicineTable(models.Model):
    subcategory_id=models.ForeignKey(SubcategoryTable, on_delete=models.CASCADE)
    name = models.CharField(max_length=90)
    description = models.TextField()
    ingredients=models.TextField()
    price=models.FloatField()
    image=models.ImageField(upload_to='photos')
    stock_quantity=models.CharField(max_length=50,choices=quantitylist)
    made_to_order=models.BooleanField()
    created_at=models.DateTimeField()

    sku=models.SmallIntegerField(null=True)
    Tag=models.CharField(max_length=10, null=True)
    status=models.CharField(max_length=15,null=True,choices=productstatuslist)

    def __str__(self):
        return self.name


    def medicine_photo(self):
        return mark_safe('<img src="{}" width="100"/>'.format(self.image.url))

    medicine_photo.allow_tags = True

class MedicineImagesTable(models.Model):
    medicine_id=models.ForeignKey(MedicineTable, on_delete=models.CASCADE)
    image_url=models.URLField()
    uploaded_at=models.DateTimeField()

class InquiryTable(models.Model):
    user=models.ForeignKey(UserTable, on_delete=models.CASCADE,null=True)
    medicine=models.ForeignKey(MedicineTable, on_delete=models.CASCADE,null=True)
    phone=models.BigIntegerField(null=True)
    number=models.CharField(max_length=5,null=True)
    societyname=models.CharField(max_length=30,null=True)
    landmark=models.CharField(max_length=30,null=True)
    street=models.CharField(max_length=30,null=True)
    city=models.CharField(max_length=30,null=True)
    pincode=models.IntegerField(null=True)
    quantity=models.IntegerField(null=True)
    status=models.CharField(max_length=30,choices=statuslist,default="Pending",null=True)
    message=models.TextField(null=True)
    created_at=models.DateTimeField(auto_now_add=True,null=True)



class Department(models.Model):
    name=models.CharField(max_length=50)
    description=models.TextField(null=True)
    img=models.ImageField(upload_to='photos',null=True)

    def department(self):
        return mark_safe('<img src="{}" width="100"/>'.format(self.img.url))

    department.allow_tags = True

    def __str__(self):
        return self.name

class Doctor(models.Model):
    name=models.CharField(max_length=50)
    specialist=models.CharField(max_length=50)
    img=models.ImageField(upload_to='photos',null=True)

    def doctors(self):
        return mark_safe('<img src="{}" width="100"/>'.format(self.img.url))

    doctors.allow_tags = True

    education=models.CharField(max_length=50,null=True)
    department=models.ForeignKey(Department,on_delete=models.CASCADE,null=True)
    experience=models.CharField(max_length=70,null=True)
    certificate=models.CharField(max_length=100,null=True)
    practicearea=models.CharField(max_length=100,null=True)
    phone=models.BigIntegerField(null=True)
    email=models.EmailField(null=True)
    desc=models.TextField(null=True)

    def __str__(self):
        return self.name


class AppointmentTable(models.Model):
    department=models.ForeignKey(Department, on_delete=models.CASCADE,null=True)
    doctor=models.ForeignKey(Doctor, on_delete=models.CASCADE,null=True)
    name=models.CharField(max_length=50,null=True)
    email=models.EmailField(null=True)
    appointment_time=models.TimeField(null=True)
    appointment_date=models.DateField(null=True)


    def __str__(self):
        return self.name

class EmailConfirmationLog(models.Model):
        user_id = models.ForeignKey(UserTable, on_delete=models.CASCADE)
        appointment_id = models.ForeignKey(AppointmentTable, on_delete=models.CASCADE)
        email = models.EmailField()
        status = models.CharField(max_length=50, choices=emailstatuslist)
        sent_at = models.DateTimeField()

class Contact(models.Model):
        name = models.CharField(max_length=50)
        email = models.EmailField()
        phone = models.BigIntegerField()
        subject = models.TextField()
        message = models.TextField()

class consultancy(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField()
    departments=models.CharField(max_length=50,choices=departmentlist)
    doctor=models.CharField(max_length=50,choices=doctorlist)


class Service(models.Model):
    name=models.CharField(max_length=50)
    desc=models.TextField(null=True)
    img=models.ImageField(upload_to='photos',null=True)

    def services(self):
        return mark_safe('<img src="{}" width="100"/>'.format(self.img.url))

    services.allow_tags = True

# class Department(models.Model):
#     name=models.CharField(max_length=50)
#     description=models.TextField(null=True)
#     img=models.ImageField(upload_to='photos',null=True)
#
#     def department(self):
#         return mark_safe('<img src="{}" width="100"/>'.format(self.img.url))
#
#     department.allow_tags = True
#
#     def __str__(self):
#         return self.name

# class Doctor(models.Model):
#     name=models.CharField(max_length=50)
#     specialist=models.CharField(max_length=50)
#     img=models.ImageField(upload_to='photos',null=True)
#
#     def doctors(self):
#         return mark_safe('<img src="{}" width="100"/>'.format(self.img.url))
#
#     doctors.allow_tags = True
#
#     education=models.CharField(max_length=50,null=True)
#     department=models.ForeignKey(Department,on_delete=models.CASCADE,null=True)
#     experience=models.CharField(max_length=70,null=True)
#     certificate=models.CharField(max_length=100,null=True)
#     practicearea=models.CharField(max_length=100,null=True)
#     phone=models.BigIntegerField(null=True)
#     email=models.EmailField(null=True)
#     desc=models.TextField(null=True)





