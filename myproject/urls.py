"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from django.urls import path
from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
path('404', views.fourzerofourpage),
    path('about', views.aboutpage),
    path('appointment', views.appointment),
    path('blog-1', views.blog1page),
    path('blog-2', views.blog2page),
    path('blog-details', views.blogdetailspage),
    path('cart', views.cartpage),
    path('case-details', views.casedetailspage),
    path('case-study', views.casestudypage),
    path('checkout', views.checkoutpage),
    path('coming-soon', views.comingsoonpage),
    path('contact', views.contactpage),
    path('departments', views.departmentspage),
    path('doctors', views.doctorspage),
    path('doctors-details/<int:id>', views.doctorsdetailspage),
    path('faq', views.faqpage),
    path('hello@medizo', views.hellomedizopage),
    path('', views.indexpage),
    path('consultancydata',views.consultancydata),
path('news-details', views.newsdetailspage),
    path('privacy-policy', views.privacypolicypage),
    path('service-details/<int:id>', views.servicedetailspage),
    path('services-1', views.services1page),
    path('services-2', views.services2page),
    path('shop', views.shoppage),
    path('shop-details', views.shopdetailspage),
    path('sign-in', views.signinpage),
    path('sign-up', views.signuppage),
    path('terms-condition', views.termsconditionpage),
    path('testimonials', views.testimonialspage),
    path('wishlist', views.wishlistpage),
    path('fetchdata', views.fetchdata),
    path('signupdata',views.signupdata),
    path('signin',views.signin),
    path('product',views.productpage),
    path('productlist',views.productlistpage),
    path('product-details/<int:id>',views.productdetailspage),
    path('book_appointment',views.book_appointment),
    path('inquiry/<int:id>',views.inquiry),
    path('fetchinquirypage',views.fetchinquirypage),
    path('signout',views.signout),
    path('departments',views.departments),
    path('services1',views.services1),
    path('servicedetails',views.servicedetails),
    path('doctors',views.doctors),
    path('doctorsdetails',views.doctorsdetails),
    path('showinquiries',views.showinquiries),
    path('showinquires',views.showinquirespage),


    # path('search',views.search)

]+ static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)

