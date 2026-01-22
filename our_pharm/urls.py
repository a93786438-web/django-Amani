from django.urls import path
from . import views
urlpatterns=[
   path('',views.login_view,name="login"),
   path('base/',views.base,name="base"),
   path('reset_password/',views.reset_password,name="reset_password"),
   path('reset_password_sent/',views.reset_password_sent,name="reset_password"),
   path('password_reset_form/',views.password_reset_form,name="reset_password_form"),
   path('admin_dashboard/',views.admin_dashboard,name="admin_dashboard"),
   path('base_template/',views.base_template,name="base_template"),
   path('base_file/',views.base_file,name="base_file"),
   path('footer/',views.footer,name="footer"),
   

   

    path("patient_list", views.patient_list, name="patient_list"),
    path("add_p/", views.add_patient, name="add_patient"),
    path("edit/<int:patient_id>/", views.edit_patient, name="edit_patient"),
    path("delete/<int:patient_id>/", views.delete_patient, name="delete_patient"),




    path('manage/', views.manage_medicine, name='manage_medicine'),
    path('add/', views.add_medicine, name='add_medicine'),
    path('logout_account/', views.logout_account, name='logout_account'),

    path('delete-medicine/<int:medicine_id>/', views.delete_medicine, name='delete_medicine'),



    path('pharmacists/', views.pharmacist_list, name='pharmacist_list'),
    path('pharmacists/add/', views.add_pharmacist, name='add_pharmacist'),
    path("delete_pharmacist/<int:pharmacist_id>/", views.delete_pharmacist, name="delete_pharmacist"),
    
    path('hod_profile/',views.hod_profile,name="hod_profile"),
    path('edit_profile/',views.edit_profile,name="edit_profile"),
    path('patient_form/',views.patient_form,name="patient_form"),
    path('add_patient_drug/', views.add_patient_drug, name='add_patient_drug'), 
    path('success/', views.success, name='success'), 
    path('view_patient_drugs/', views.view_patient_drugs, name='view_patient_drugs'),
    path('access_denied/', views.access_denied, name='access_denied'),
    path('delete_patient_drug/<int:medicine_id>/', views.delete_patient_drug, name='delete_patient_drug'),

   
    


     
]
