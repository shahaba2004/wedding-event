"""
URL configuration for event project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from app import views






urlpatterns = [
    path('admin/', admin.site.urls),
    path('home',views.home,name='home'),
    path('login/',views.Login,name='login'),
    path('logout/',views.logout_view,name='logout'),
    path('RSVP/',views.rsvp_submit,name='RSVP'),
    path('pass/',views.password,name='password'),
    path('register/',views.register,name='register'),
    path('',views.index,name=''),
    # path('password_reset/',views.password_reset_request,name='password_reset'),
    path('add_guest/',views.add_guest,name='add_guest'),
    path('update_guest/<int:id>/',views.update_guest,name='update_guest'),
    path('delete_guest/<int:id>/',views.delete_guest,name='delete_guest'),
    path('view_guest/',views.view_guest_list,name='view_guest'),
    path('update_rsvp_status/<int:id>/',views.update_rsvp_status,name='update_rsvp_status'),
    path('mark_attendance/<int:id>/',views.mark_attendance,name='mark_attendance'),
    path('add_vendor/',views.add_vendor,name='add_vendor'),
    path('update_vendor/<int:id>/', views.update_vendor, name='update_vendor'),
    path('delete_vendor/<int:id>/', views.delete_vendor, name='delete_vendor'),
    path('view_vendors/', views.view_vendors, name='view_vendors'),
    path('assign_vendor/<int:id>/', views.assign_vendor_to_event, name='assign_vendor'),
    path('add_budget/',views.add_budget_category,name='add_budget'),
    path('update_spent/<int:id>/', views.update_spent_amount, name='update_spent_amount'),
    path('view_budget/', views.view_budget_summary, name='view_budget'),
    path('delete_budget/<int:id>/', views.delete_budget_entry, name='delete_budget'),
    path('add_event/', views.add_event, name='add_event'),
    path('view_event/', views.view_event_schedule, name='view_event'),
    path('update_event/<int:id>/', views.update_event, name='update_event'),
    path('delete_event/<int:id>/', views.delete_event, name='delete_event'),
    path('assign_event_vendor/<int:id>/', views.assign_vendor, name='assign_event_vendor'),
    # path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    # path('admin_login/', views.admin_login, name='admin_login'),


]

