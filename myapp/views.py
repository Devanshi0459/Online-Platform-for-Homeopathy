from django.shortcuts import render,redirect
from django.contrib import messages
from .models import *
from django.db.models import Q
from django.core.paginator import Paginator
from django.contrib.auth.hashers import check_password
from django.template.loader import render_to_string
from django.core.mail import send_mail


# Create your views here.
def fourzerofourpage(request):
    return render(request,"404.html")

def aboutpage(request):
    return render(request,"about.html")

def appointment(request):
    departments = Department.objects.all()
    doctors = None  # Initialize doctors as None
    selected_department_name = None  # Initialize selected department name

    # Initialize context dictionary
    context = {
        "data1": departments,
        "data2": doctors,
        "selected_department_name": selected_department_name  # Pass the selected department name (if any)
    }

    # Always attempt to get the department ID from the request
    department_id = request.POST.get('department')
    if department_id:
        # Fetch doctors based on the selected department
        doctors = Doctor.objects.filter(department_id=department_id)
        context["data2"] = doctors  # Update doctors in context

        # Get the name of the selected department
        try:
            selected_department = Department.objects.get(id=department_id)
            selected_department_name = selected_department.name
            context["selected_department_name"] = selected_department_name  # Update selected department name in context
        except Department.DoesNotExist:
            context["selected_department_name"] = None  # Handle case where department does not exist

        context["selected_department"] = department_id  # Pass the selected department ID
    return render(request,"appointment.html",context)

def blog1page(request):
    return render(request,"blog-1.html")

def blog2page(request):
    return render(request,"blog-2.html")

def blogdetailspage(request):
    return render(request,"blog-details.html")

def cartpage(request):
    return render(request,"cart.html")

def casedetailspage(request):
    return render(request,"case-details.html")

def casestudypage(request):
    return render(request,"case-study.html")

def checkoutpage(request):
    return render(request,"checkout.html")

def comingsoonpage(request):
    return render(request,"coming-soon.html")

def contactpage(request):
    return render(request,"contact.html")

def departmentspage(request):
    fetchdoctor = Department.objects.all()
    context = {
        "data": fetchdoctor
    }
    return render(request,"departments.html",context)

def doctorspage(request):
    fetchdoctor = Doctor.objects.all()
    departments = Department.objects.all()
    doctors = None  # Initialize doctors as None
    selected_department_name = None  # Initialize selected department name

    # Initialize context dictionary
    context = {
        "data": fetchdoctor,
        "data1": departments,
        "data2": doctors,
        "selected_department_name": selected_department_name  # Pass the selected department name (if any)
    }

    # Always attempt to get the department ID from the request
    department_id = request.POST.get('department')
    if department_id:
        # Fetch doctors based on the selected department
        doctors = Doctor.objects.filter(department_id=department_id)
        context["data2"] = doctors  # Update doctors in context

        # Get the name of the selected department
        try:
            selected_department = Department.objects.get(id=department_id)
            selected_department_name = selected_department.name
            context["selected_department_name"] = selected_department_name  # Update selected department name in context
        except Department.DoesNotExist:
            context["selected_department_name"] = None  # Handle case where department does not exist

        context["selected_department"] = department_id  # Pass the selected department ID


    return render(request,"doctors.html",context)

def doctorsdetailspage(request,id):
    singledoctor = Doctor.objects.get(id=id)
    departments = Department.objects.all()
    doctors = None  # Initialize doctors as None
    selected_department_name = None  # Initialize selected department name

    # Initialize context dictionary
    context = {
        "ddata": singledoctor,
        "data1": departments,
        "data2": doctors,
        "selected_department_name": selected_department_name  # Pass the selected department name (if any)
    }

    # Always attempt to get the department ID from the request
    department_id = request.POST.get('department')
    if department_id:
        # Fetch doctors based on the selected department
        doctors = Doctor.objects.filter(department_id=department_id)
        context["data2"] = doctors  # Update doctors in context

        # Get the name of the selected department
        try:
            selected_department = Department.objects.get(id=department_id)
            selected_department_name = selected_department.name
            context["selected_department_name"] = selected_department_name  # Update selected department name in context
        except Department.DoesNotExist:
            context["selected_department_name"] = None  # Handle case where department does not exist

        context["selected_department"] = department_id  # Pass the selected department ID


    return render(request,"doctors-details.html",context)

def faqpage(request):
    return render(request,"faq.html")

def hellomedizopage(request):
    return render(request,"hello@medizo.html")

def indexpage(request):
    fetchdata = Service.objects.all()[:3]
    fetchdoctor = Doctor.objects.all()[:3]


    # set up pagination

    # paginator = Paginator(fetchdata, per_page=3)
    # page_number = request.GET.get("page")
    # page_obj = paginator.get_page(page_number)

    context = {
        # "pdata":page_obj,
        "data": fetchdata,
        "ddata":fetchdoctor
    }
    return render(request,"index.html",context)

def showinquiries(request):
    user=request.session["log_id"]
    inquiries = InquiryTable.objects.filter(user=user).order_by('-created_at')  # Get all inquiries ordered by date
    context={
        "data":inquiries
    }
    return render(request,"showinquiries.html",context)

def newsdetailspage(request):
    return render(request,"news-details.html")

def showinquirespage(request):
    user = request.session["log_id"]
    inquiries = InquiryTable.objects.filter(user=user).order_by('-created_at')  # Get all inquiries ordered by date
    context = {
        "data": inquiries
    }
    return render(request,"showinquires.html",context)

def privacypolicypage(request):
    return render(request,"privacy-policy.html")

def servicedetailspage(request,id):
    singledata = Service.objects.get(id=id)
    context = {
        "sdata": singledata
    }

    return render(request,"service-details.html",context)

def services1page(request):
    fetchdata = Service.objects.all()
    context = {
        "data": fetchdata
    }

    return render(request,"services-1.html",context)

def services2page(request):
    return render(request,"services-2.html")

def shoppage(request):
    fetchdata = MedicineTable.objects.all()
    context = {
        "data":fetchdata
    }

    return render(request,"shop.html",context)

def shopdetailspage(request):
    return render(request,"shop-details.html")

def signinpage(request):
    return render(request,"sign-in.html")

def signuppage(request):
    return render(request,"sign-up.html")

def termsconditionpage(request):
    return render(request,"terms-condition.html")

def testimonialspage(request):
    return render(request,"testimonials.html")

def wishlistpage(request):
    return render(request,"wishlist.html")

def inquiry(request,id):
    fetchdata=MedicineTable.objects.get(id=id)

    context={
        "pid":id,
        "data":fetchdata,

    }

    return render(request,"inquiry.html",context)

def fetchinquirypage(request):
    name=request.session["log_id"]
    pid=request.POST.get("pid")
    phone=request.POST.get("phone")
    number=request.POST.get("number")
    societyname=request.POST.get("societyname")
    landmark=request.POST.get("landmark")
    street=request.POST.get("street")
    city=request.POST.get("city")
    pincode=request.POST.get("pincode")
    quantity=request.POST.get("quantity")
    status=request.POST.get("status")
    message=request.POST.get("message")



    fetchdata = InquiryTable.objects.all()
    context = {
        "inquirydata": fetchdata
    }

    # print(name)
    # print(phone)
    # print(number)
    # print(societyname)
    # print(landmark)
    # print(street)
    # print(city)
    # print(pincode)
    # print(quantity)
    # print(status)
    # print(message)



    insertquery=InquiryTable(user=UserTable(id=name),medicine=MedicineTable(id=pid),phone=phone,number=number,
                             societyname=societyname,landmark=landmark,street=street,city=city,pincode=pincode,quantity=quantity,status=status,message=message)
    insertquery.save()
    # Retrieve the logged-in user's email
    user = UserTable.objects.get(id=name)
    user_email = user.email
    # Retrieve the medicine name using the medicine ID
    medicine = MedicineTable.objects.get(id=pid)
    medicine_name = medicine.name  # Assuming the Medicine model has a 'name' field

    # Prepare email content using the HTML template
    email_message = render_to_string('inquiry_confirmation_email.html', {
        'user_name': user.full_name,
        'medicine_name': medicine_name,
        'medicine_id': pid,
        'quantity': quantity,
        'phone': phone,
        'number': number,
        'society_name': societyname,
        'landmark': landmark,
        'street': street,
        'city': city,
        'pincode': pincode,
        'message': message,
    })

    subject = 'Inquiry Confirmation'
    recipient_list = [user_email]  # Send email to the logged-in user

    # Send email
    send_mail(
        subject,
        'This is a fallback message if HTML is not supported.',
        'your_email@gmail.com',  # Replace with your email
        recipient_list,
        fail_silently=False,
        html_message=email_message  # Send as HTML
    )
    messages.success(request, "Inquiry Generated")

    return render(request,"inquiry.html",context)

def productdetailspage(request,id):
    productdata=MedicineTable.objects.get(id=id)
    context={
        "data":productdata
    }
    return render(request,"product-details.html",context)

def productpage(request):
    fetchdata = MedicineTable.objects.all()
    context = {
        "data": fetchdata
    }
    return render(request,"product.html",context)

def productlistpage(request):
    return render(request,"productlist.html")

# def fetchshoppage(request):
#     return render(request,"shop.html",context)



def fetchdata(request):
    name=request.POST.get("name")
    email=request.POST.get("email")
    phno=request.POST.get("phone_number")
    subject=request.POST.get("msg_subject")
    msg=request.POST.get("message")
    fetchdata=Contact.objects.all()
    context={
        "contactdata":fetchdata
    }


    print(name)
    print(email)
    print(phno)
    print(subject)
    print(msg)

    insertquery = Contact(name=name,email=email,phone=phno,subject=subject,message=msg)
    insertquery.save()
    messages.success(request, "Message Sent Successfully!")

    return render(request, "contact.html",context)

def consultancydata(request):
    name=request.POST.get("name")
    email=request.POST.get("email")
    departments=request.POST.get("Choose Departments")
    doctor=request.POST.get("Choose Doctor")
    fetchdata=consultancy.objects.all()
    context={
        "consultancydata":fetchdata
    }


    print(name)
    print(email)
    print(departments)
    print(doctor)


    insertquery = consultancy(name=name,email=email,departments=departments,doctor=doctor)
    insertquery.save()
    messages.success(request, "Message Sent Successfully!")

    return render(request, "index.html",context)



def book_appointment(request):
        department = request.POST.get('department')
        doctor = request.POST.get('doctor')
        name = request.POST.get('name')
        email = request.POST.get('email')
        appointment_time = request.POST.get('appointment_time')
        appointment_date = request.POST.get('appointment_date')

        # Create a new appointment instance
        insertquery = AppointmentTable(
            department=Department(id=department),
            doctor=Doctor(id=doctor),
            name=name,
            email=email,
            appointment_time=appointment_time,
            appointment_date=appointment_date
        )
        insertquery.save()
        messages.success(request, "Appointment booked successfully!")
        return redirect('/appointment')
# def search(request):
#     search_keyword=request.POST.get("keyword")
#     print(search_keyword)
#     fetchdata=MedicineTable.objects.filter(Q(name__icontains=search_keyword)| Q(description__icontains=search_keyword))
#     context = {
#             "data":fetchdata
#         }
#     return render(request,"product.html",context)





def signupdata(request):
    if request.method == "POST":
        uname = request.POST.get("name")
        identifier = request.POST.get("email")
        phno=request.POST.get("phone_number")
        password = request.POST.get("password")
        image=request.FILES["image"]
        city=request.POST.get("city")
        state=request.POST.get("state")

        # Hash the password before saving
        # hashed_password = make_password(password)

        # Create a new user
        new_user = UserTable(full_name=uname,email=identifier,phone_number=phno,password=password,user_dp=image,city=city,state=state)
        new_user.save()

        # Log the user in by creating a session
        request.session["log_id"] = new_user.id
        request.session["log_name"] = new_user.full_name  # Assuming you want the username
        request.session["log_email"] = new_user.email

        print("session name:", request.session["log_name"])
        return redirect("/sign-in")
        messages.success(request, "Sign-up is Successfully!")

    # return render(request, "sign-up.html")

def signin(request):
    # uname=request.POST.get("name")
    identifier = request.POST.get("name")  # Email or phone
    password = request.POST.get("password")
    try:
        # Check if identifier is email or phone number and get corresponding user
        if '@' in identifier:
            userdata = UserTable.objects.get(email=identifier,password=password)
        else:
            userdata = UserTable.objects.get(phone_number=identifier,password=password)
        print(userdata)

        # If user is found, store session variables

        request.session["log_id"] = userdata.id
        request.session["log_name"] = userdata.full_name
        request.session["log_email"] = userdata.email
        # request.session["log_username"] = userdata.username  # Assuming the 'name' field exists in your model

        print("session name:", request.session["log_name"])
        messages.success(request,"Login Successfully")
        return redirect("/")

    except:
        messages.error(request, "Invalid Credentials!")
        return render(request, "sign-in.html")


def signout(request):
    try:
        del request.session["log_id"]
        del request.session["log_name"]
        del request.session["log_email"]

    except:
        pass
    return redirect("/sign-in")


def departments(request):
    fetchdoctor=Department.objects.all()

    # set up pagination

    paginator=Paginator(fetchdoctor,per_page=3)
    page_number=request.GET.get("page")
    page_obj=paginator.get_page(page_number)

    context={
        "data":page_obj
    }

    return render(request,"departments.html",context)

def services1(request):
    fetchdata=Service.objects.all()

    # set up pagination

    paginator = Paginator(fetchdata, per_page=3)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "data": page_obj
    }
    return render(request,"services-1.html",context)

def servicedetails(request,id):
    singledata=Service.objects.get(id=id)
    context={
        "sdata":singledata
    }
    return render(request,"service-details.html",context)

def doctors(request):
    fetchdoctor=Doctor.objects.all()

    # set up pagination

    paginator = Paginator(fetchdoctor, per_page=3)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "data": page_obj
    }
    return render(request,"doctors.html",context)

def doctorsdetails(request,id):
    singledoctor=Doctor.objects.get(id=id)
    context={
        "ddata":singledoctor
    }
    return render(request,"doctors-details.html",context)
