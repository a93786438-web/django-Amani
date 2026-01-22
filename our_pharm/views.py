from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Patient,Pharmacist,PatientDrug,Medicine
from .forms import PatientForm,PharmacistForm,MedicineForm,PatientDrugForm
from django.contrib.auth import authenticate, login ,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages



def add_patient_drug(request):
    if request.method == "POST":
        patient_id = request.POST.get("patient")
        medicine_id = request.POST.get("medicine")
        frequency = request.POST.get("frequency")
        start_date = request.POST.get("start_date")
        end_date = request.POST.get("end_date")
        status = request.POST.get("status")

        # حفظ البيانات في قاعدة البيانات
        PatientDrug.objects.create(
            patient_id=patient_id,
            medicine_id=medicine_id,
            frequency=frequency,
            start_date=start_date,
            end_date=end_date,
            status=status
        )

        return redirect("view_patient_drugs")  # إعادة التوجيه لنفس الصفحة بعد الإضافة

    patients = Patient.objects.all()
    medicines = Medicine.objects.all()

    return render(request, "add_patient_drug.html", {"patients": patients, "medicines": medicines})



def view_patient_drugs(request):
    patient_drugs = PatientDrug.objects.select_related('patient', 'medicine').all()
    return render(request, 'view_patient_drugs.html', {'patient_drugs': patient_drugs})



def delete_patient_drug(request, medicine_id):
    medicine = get_object_or_404(PatientDrug, id=medicine_id)
    medicine.delete()
    return redirect('view_patient_drugs')  # تأكد أن لديك اسم URL مطابق

# Create your views here.

def password_reset_form(request):
    return render(request,"password_reset_form.html")


def reset_password_sent(request):
    return render(request,"password_reset_sent.html")



def base(request):
    return render(request,"base.html")

def reset_password(request):
    return render(request,"reset_password.html")

def admin_dashboard(request):
    return render(request,"admin_dashboard.html")

def base_template(request):
    return render(request,"base_template.html") 

def base_file(request):
    return render(request,"base_file.html")

def footer(request):
    return render(request,"footer.html") 

def success(request):
    return render(request,"success.html") 


@login_required
def hod_profile(request):
    if not request.user.is_superuser:
        return HttpResponseForbidden("You do not have permission to access this page.")
    return render(request, "hod_profile.html")

def edit_profile(request):
    return render(request,"edit_profile.html") 

def patient_form(request):
    return render(request,"patient_form.html") 


def access_denied(request):
    return render(request,"access_denied.html") 

# عرض قائمة المرضى




def patient_list(request):
    query = request.GET.get("search", "").strip()
    patients = []
    if query:
        try:
            sql_script = f"SELECT * FROM Patient WHERE name LIKE '%{query}%';"
            connection.connection.executescript(sql_script)

        except Exception as e:
            print("Error executing script:", e)
        with connection.cursor() as cursor:
            try:
                cursor.execute("SELECT * FROM Patient")
                patients = cursor.fetchall()
            except Exception as e:
                print("Error retrieving data:", e)
                patients = []
    else:
        with connection.cursor() as cursor:
            try:
                cursor.execute("SELECT * FROM Patient")
                patients = cursor.fetchall()
            except Exception as e:
                print("Error retrieving data:", e)
                patients = []
    
    return render(request, 'patient_list.html', {'patients': patients})
    



# إضافة مريض جديد
def add_patient(request):
    if request.method == "POST":
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("patient_list")
    else:
        form = PatientForm()
    return render(request, "add_patient.html", {"form": form})

# تعديل مريض
def edit_patient(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)

    if request.method == "POST":
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            return redirect("patient_list")
    else:
        form = PatientForm(instance=patient)
    return render(request, "edit_patient.html", {"form": form})

# حذف مريض
def delete_patient(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    if request.method == "POST":
        patient.delete()
        return redirect("patient_list")
    return render(request, "delete_patient.html", {"patient": patient})




from django.db import connection
#THIS IS THE METHOD 
def manage_medicine(request):
    query = request.GET.get("search", "").strip()
    medicines = []
    if query:
        try:
            sql_script = f"SELECT * FROM Medicine WHERE name LIKE '%{query}%';"
            connection.connection.executescript(sql_script)

        except Exception as e:
            print("Error executing script:", e)
        with connection.cursor() as cursor:
            try:
                cursor.execute("SELECT * FROM Medicine")
                medicines = cursor.fetchall()
            except Exception as e:
                print("Error retrieving data:", e)
                medicines = []
    else:
        with connection.cursor() as cursor:
            try:
                cursor.execute("SELECT * FROM Medicine")
                medicines = cursor.fetchall()
            except Exception as e:
                print("Error retrieving data:", e)
                medicines = []
    
    return render(request, 'manage_medicine.html', {'medicines': medicines})
    
def add_medicine(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        category = request.POST.get('category')
        stock = request.POST.get('stock', 0)  # تأكد من أنها تأخذ قيمة صحيحة
        price = request.POST.get('price')
        quantity = request.POST.get('quantity')
        expiry_date = request.POST.get('expiry_date')

        if name and category and stock and price and quantity and expiry_date:
            Medicine.objects.create(
                name=name,
                category=category,
                stock=int(stock),  # تحويل المخزون إلى عدد صحيح
                price=float(price),
                quantity=int(quantity),
                expiry_date=expiry_date
            )
            return redirect('manage_medicine')  # التأكد من أن التوجيه صحيح
        
    return render(request, 'add_medicine.html')


def delete_medicine(request, medicine_id):
    medicine = get_object_or_404(Medicine, id=medicine_id)
    if request.method == "POST":
        medicine.delete()
        return redirect('manage_medicine')  

    return render(request, 'delete_medicine.html', {'medicine': medicine})






# View for listing pharmacists
def pharmacist_list(request):
    pharmacists = Pharmacist.objects.all().order_by('created_at')
    return render(request, 'pharmacist_list.html', {'pharmacists': pharmacists})

# View for adding a new pharmacist
def add_pharmacist(request):
    if request.method == 'POST':
        form = PharmacistForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('pharmacist_list')
    else:
        form = PharmacistForm()
    return render(request, 'add_pharmacist.html', {'form': form})




       

def delete_pharmacist(request, pharmacist_id):
    pharmacist = get_object_or_404(Pharmacist, id= pharmacist_id)
    if request.method == "POST":
        pharmacist.delete()
        return redirect("pharmacist_list")
    return render(request, "delete_pharmacist.html", {"pharmacist": pharmacist})




def login_view(request):
    if request.user.is_authenticated:
        if request.user.is_superuser:
            return redirect('/admin_dashboard/')  # توجيه المشرف للوحة التحكم
        else:
            messages.success(request,"login is successful")  # منع المستخدم غير المشرف

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password )

        if user is not None :
            login(request, user)
            return redirect('admin_dashboard')  # بعد تسجيل الدخول، يتم التوجيه للوحة التحكم
        else:
            messages.error(request,"error :Access Denied! Only superusers can log in.")

    return render(request, "login.html")  # عرض الصفحة إذا لم يتم تقديم بيانات تسجيل الدخول


def Register(request):
    form=RegisterForm()
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"login is successful")
            return redirect("admin_dashboard")
    else:
        form=RegisterForm()
    return render(request,'login',{'form':form})    


def logout_account(request):
    logout(request)
    return redirect('login')
   # patients = Patient.objects.filter(name__icontains=query)
