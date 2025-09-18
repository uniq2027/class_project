from django.shortcuts import render

from django.http import HttpResponse

# Create your views here.


def home(request):
    return HttpResponse("hello ...django")


def fan(request):
    return render(request,'index.html') 


def  admin(request):
    print("method:",request.POST)
    if request.method=="POST":
        name=request.POST.get("username")
        password=request.POST.get("password")
        return render(request,'dashboard.html',{"data":name,"pass":password})
      
    
    return render(request,'login.html',{"data":"welcome LOGIN page..!"})



#__________________________________________________________________________________

from .forms import ContactForm


def login(request):
    if request.method=='POST':
        form=ContactForm(request.POST)
        if form.is_valid():
            return HttpResponse("data received...!")
        else:
            return HttpResponse("data not received...!")
    else:
        received_form=ContactForm()
        return render(request,'dj_form.html',{'get_form':received_form})




#__________________________________________________________________________________



from .models import Product

def product(request):
    if request.method=="POST":
       get_name=request.POST.get("name")
       get_price=request.POST.get("price")
       get_description=request.POST.get("description")

       Product.objects.create(name=get_name,price=get_price,description=get_description)

       return HttpResponse("data send to database...")
    

    
    return render(request,"login.html")

from django.db.models.functions import Lower
from django.db.models import Sum, Avg, Min, Max
from django.db.models import Prefetch
from .models import Author,Book,Course,Student

from django.db.models import Q,F




def display(request):
    # p=Product.objects.all()
    # s=Product.objects.get(id=0)
    # F1=Product.objects.filter(name="fan")
    # F2=Product.objects.filter(price__gte=500)  #price>=500
    # E=Product.objects.exclude(name="monitor")

    # pd = Product.objects.get(id=4)
    # pd.name = "ZOO"
    # pd.save()

    # Product.objects.filter(name="tv").update(name="Television movie")

    # pd_d = Product.objects.get(id=7)
    # pd_d.delete()


    # Product.objects.filter(name="mobilephone").delete()



    # O=Product.objects.all().order_by('name')
    # O = Product.objects.all().order_by(Lower("name"))
    # O=Product.objects.filter(name__iexact="laptops")

    # I=Product.objects.all()[:3]

    # C=Product.objects.count()

    # E=Product.objects.filter(name="laptop").exists()

    # A=Product.objects.aggregate(Avg('price'))
    # S=Product.objects.aggregate(Sum('price'))

    # D=Product.objects.values('price').distinct()

    # V=Product.objects.values('name', 'price')
    # OO=Product.objects.only('name')

    # author = Author.objects.get(id=1)
    # All=author.book_set.all()

    # books = Book.objects.select_related('author').all()
    # authors = Author.objects.prefetch_related("book_set")


    # student = Student.objects.get(id=3)
    # SM=student.courses.all()

   
    # SM1 = Student.objects.prefetch_related('courses').get(id=3)
    #               # courses of student
    
    # course = Course.objects.get(id=1)
    # CM=course.student_set.all() 
    # CM1 = Course.objects.prefetch_related('students').get(id=1)

     
    # QD=Product.objects.filter(Q(name="laptop")&Q(price__gte=400))
    # QD=Product.objects.filter(~Q(name="laptop"))

    # FD1=Product.objects.filter(id__lt=F('price'))

    FD2=Product.objects.update(price=F('price')+67)

    # __lt
    # __gt
    # __gte
    # __lte
    # __exact
    # __contains
    # __starstwith
    # __endswith


    R=Product.objects.raw('SELECT * from product')

 
    return render(request,"dashboard.html",{"P_s":R}) 

#__________________________________________________________________________________

from .models import  StudentRegistration
from .forms import Registration

def Register(request):
    if request.method=="POST":
        form=Registration(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("data sand to database....")
    
    else:
        get_form=Registration()
        return render(request,"register.html",{"get_form":get_form})




#__________________________________________________________________________________

from django.shortcuts import render, redirect
from .forms import JobApplicationForm
from .models import JobApplication

def job_application_view(request):
    if request.method == "POST":   # 🟢 User form submit panninadhunnu check
        form = JobApplicationForm(request.POST, request.FILES)
        if form.is_valid():        # 🟢 validation (clean_email etc.) success ahnu check
            form.save()
            return HttpResponse("success_page")  # ✅ save aana aprm success page ku redirect
    else:
        form = JobApplicationForm()   # 🔹 First time GET request na empty form kaatum

    return render(request, "job_application.html", {"form": form})



#__________________________________________________________________________________



from django.shortcuts import render, redirect
from .forms import AppointmentForm

def book_appointment(request):
    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():     # 🟢 validation check (custom clean() also runs)
            form.save()         # ✅ DB save
            return redirect("success")   # success page ku redirect pannalaam
    else:
        form = AppointmentForm()

    return render(request, "book_appointment.html", {"form": form})


def success(request):
    return render(request, "success.html")



#__________________________________________________________________________________














#__________________________________________________________________________________




# http methods


# GET                               get
# order/====>views.py===>product(request)===>if request.method=="post"
#                                              False
                                               
#                 from<===loging.html <==
       
#        name=sam
#        price=123
#        description=good  

#       submit       ===>method=post(name=sam, price=123, description=good  )/order





print(" hello, I am arun i cloned the project ")
print(" hello, I am arun i cloned the project1 ")
print(" hello, I am arun i cloned the project2 ")
print(" hello, I am arun i cloned the project3 ")
print(" hello, I am arun i cloned the project4 ")