from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password
from django.contrib import messages
from django.conf import settings
from .models import Guest
from .models import Vendor,Event_schedule
from .models import Budget
from datetime import datetime
from app.models import Guest, Vendor, Budget, Event_schedule
from django.db import models






def home(request):
    return render(request,'home.html')

def Login(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(username=username,password=password)
        if user is not None:
            login(request,user)
            return render(request,'home.html')
        else:
            context = {'error': 'Password and Username doesnt match'}
            return render(request, 'login.html', context)
    else:   
        return render(request,'login.html')




def logout_view(request):
    logout(request)
    return redirect('login')

def rsvp_submit(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        attending = request.POST.get("attending")
        guests = request.POST.get("guests")

        return HttpResponse(f"Thanks {name}! RSVP saved. Attending: {attending}, Guests: {guests},Email:{email}")

    return redirect("home")




# def admin_login(request):
#     if request.method == 'POST':
#         username = request.POST.get('username')
#         password = request.POST.get('password')

    
#         user = authenticate(request, username=username, password=password)

        
#         if user is not None and user.is_staff:
#             login(request, user)
#             messages.success(request, f"Welcome back, {user.username}!")
#             return redirect('admin_dashboard')
#         else:
#             messages.error(request, "Invalid username or password.")
#             return render(request, 'admin_login.html', {'error': "Invalid credentials."})

    
#     return render(request, 'admin_login.html')

def index(request):
    return render(request, 'index.html')


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Authenticate normal user
        user = authenticate(username=username, password=password)

        if user is not None:
            if user.is_staff or user.is_superuser:
                # Optional: prevent admin users from logging in here
                messages.error(request, "Admins must log in through the admin page.")
                return redirect('login')

            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect('home')  # Go to home page
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('user_login')  # Stay on login page

    return render(request, 'users_login.html')  # Show login page







def password(request):
    return render(request,'login.html')


# def password_reset_request(request):
#     if request.method == "POST":
#         email = request.POST.get('email')
#         form = PasswordResetForm({'email': email})
#         if form.is_valid():
#             form.save(
#                 request=request,
#                 from_email=settings.DEFAULT_FROM_EMAIL,
#                 email_template_name='password_reset_email.html'
#             )
#             messages.success(request, "Password reset email has been sent.")
#             return redirect('login')
#     else:
#         form = PasswordResetForm()
#     return render(request, 'password_reset.html', {'form': form})



User = get_user_model()

def register(request):
    if request.method == "POST":
        name = request.POST.get("Name")
        email = request.POST.get("email")
        phone = request.POST.get("Phone")
        username = request.POST.get("username")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")
        user_type = request.POST.get("user_type")

        if password1 != password2:
            messages.error(request, "Passwords do not match.")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect("register")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return redirect("register")

        user = User.objects.create(
            username=username,
            Name=name,
            email=email,
            Phone=phone,
            user_type=user_type,
            password=make_password(password1),
        )
        user.save()


        messages.success(request, "Registration successful! Please log in.")
        return redirect("login")

    return render(request, "register.html")

def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request,'about.html')


def add_guest(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        contact = request.POST.get('contact')
        email = request.POST.get('email')

        Guest.objects.create(name=name, contact=contact, email=email)
        messages.success(request, "Guest added successfully!")
        return redirect('view_guest')

    return render(request, 'add_guest.html')


def update_guest(request, id):
    guest = get_object_or_404(Guest, id=id)

    if request.method == 'POST':
        guest.name = request.POST.get('name')
        guest.contact = request.POST.get('contact')
        guest.email = request.POST.get('email')
        guest.save()
        messages.success(request, "Guest details updated!")
        return redirect('add_guest')

    return render(request, 'update_guest.html', {'guest': guest})

def delete_guest(request, id):
    guest = get_object_or_404(Guest, id=id)
    guest.delete()
    messages.success(request, "Guest deleted successfully!")
    return redirect('view_guest')

def view_guest_list(request):
    guests = Guest.objects.all()
    return render(request, 'view_guest.html', {'guests': guests})


def update_rsvp_status(request, id):
    guest = get_object_or_404(Guest, id=id)
    if request.method == 'POST':
        new_status = request.POST.get('rsvp_status')
        guest.rsvp_status = new_status
        guest.save()
        messages.success(request, f"RSVP updated to {new_status} for {guest.name}.")
    return redirect('view_guest')


def mark_attendance(request, id):
    guest = get_object_or_404(Guest, id=id)
    guest.attendance = 'Present'
    guest.save()
    messages.success(request, f"{guest.name} marked as Present.")
    return redirect('view_guest')

def add_vendor(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        service_type = request.POST.get('service_type')
        contact = request.POST.get('contact')
        cost = request.POST.get('cost')

        Vendor.objects.create(
            name=name,
            service_type=service_type,
            contact=contact,
            cost=cost
        )
        messages.success(request, "Vendor added successfully!")
        return redirect('view_vendors')

    return render(request, 'add_vendor.html')

def update_vendor(request, id):
    vendor = get_object_or_404(Vendor, id=id)
    if request.method == 'POST':
        vendor.name = request.POST.get('name')
        vendor.service_type = request.POST.get('service_type')
        vendor.contact_info = request.POST.get('contact')
        vendor.contract_cost = request.POST.get('cost')
        vendor.save()
        messages.success(request, "Vendor details updated successfully!")
        return redirect('view_vendors')

    return render(request, 'update_vendor.html', {'vendor': vendor})

def delete_vendor(request, id):
    vendor = get_object_or_404(Vendor, id=id)
    vendor.delete()
    messages.success(request, "Vendor deleted successfully!")
    return redirect('view_vendors')


def view_vendors(request):
    vendors = Vendor.objects.all()
    return render(request, 'view_vendors.html', {'vendors': vendors})

def assign_vendor_to_event(request, id):
    vendor = get_object_or_404(Vendor, id=id)
    if request.method == 'POST':
        event_name = request.POST.get('event_assigned')
        vendor.event_assigned = event_name
        vendor.save()
        messages.success(request, f"{vendor.name} assigned to {event_name}.")
        return redirect('view_vendors')

    return render(request, 'assign_vendor.html', {'vendor': vendor})


def add_budget_category(request):
    if request.method == 'POST':
        category = request.POST.get('category')
        allocated = request.POST.get('allocated_amount')

        if not category or not allocated:
            messages.error(request, "Please fill all fields.")
            return redirect('add_budget')

        Budget.objects.create(
            category=category,
            allocated_amount=allocated,
            spent_amount=0
        )
        messages.success(request, "Budget category added successfully!")
        return redirect('view_budget')

    return render(request, 'add_budget.html')

def update_spent_amount(request, id):
    budget = get_object_or_404(Budget, id=id)
    if request.method == 'POST':
        spent = request.POST.get('spent_amount')
        if spent:
            budget.spent_amount = spent
            budget.save()
            messages.success(request, f"Updated spent amount for {budget.category}")
            return redirect('view_budget')
    return render(request, 'update_spent_amount.html', {'budget': budget})


def view_budget_summary(request):
    budgets = Budget.objects.all()
    return render(request, 'view_budget.html', {'budgets': budgets})


def delete_budget_entry(request, id):
    budget = get_object_or_404(Budget, id=id)
    budget.delete()
    messages.success(request, f"{budget.category} deleted successfully!")
    return redirect('view_budget')




def add_event(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        date_time_str = request.POST.get('date_time')
        location = request.POST.get('location')

        date_time = datetime.fromisoformat(date_time_str)

        Event_schedule.objects.create(
            title=title,
            date_time=date_time,
            location=location
        )
        messages.success(request, "Event added successfully!")
        return redirect('view_event')

    return render(request, 'add_event.html')

def view_event_schedule(request):
    events = Event_schedule.objects.all()
    return render(request, 'view_event.html', {'events': events})

from datetime import datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Event_schedule

def update_event(request, id):
    event = get_object_or_404(Event_schedule, id=id)
    
    if request.method == 'POST':
        title = request.POST.get('name')
        date_time_str = request.POST.get('date_time')
        location = request.POST.get('location')

    
        try:
            
            event.date_time = datetime.fromisoformat(date_time_str)
        except Exception as e:
            messages.error(request, f"Invalid date/time format: {e}")
            return redirect('update_event', id=id)

        
        event.title = title
        event.location = location

        
        event.save()
        messages.success(request, "Event updated successfully!")
        return redirect('view_event')

    return render(request, 'update_event.html', {'event': event})

def delete_event(request, id):
    event = get_object_or_404(Event_schedule, id=id)
    event.delete()
    messages.success(request, "Event deleted successfully!")
    return redirect('view_event')

def assign_vendor(request, id):
    event = get_object_or_404(Event_schedule, id=id)
    vendors = Vendor.objects.all()
    if request.method == 'POST':
        vendor_id = request.POST.get('vendor_id')
        vendor = Vendor.objects.get(id=vendor_id)
        event.vendor_assigned = vendor
        event.save()
        messages.success(request, f"Vendor {vendor.name} assigned to {event.title}.")
        return redirect('view_event')
    return render(request, 'assign_event_vendor.html', {'event': event, 'vendors': vendors})



# def admin_dashboard(request):
#     total_guests = Guest.objects.count()
#     total_vendors = Vendor.objects.count()
#     total_events = Event_schedule.objects.count()
#     total_budget = Budget.objects.aggregate(total_allocated=models.Sum('allocated_amount'))['total_allocated'] or 0
#     total_spent = Budget.objects.aggregate(total_spent=models.Sum('spent_amount'))['total_spent'] or 0

#     context = {
#         'total_guests': total_guests,
#         'total_vendors': total_vendors,
#         'total_events': total_events,
#         'total_budget': total_budget,
#         'total_spent': total_spent,
#     }
#     return render(request, 'admin_dashboard.html', context)