
from django.urls import path
from . import views

urlpatterns = [
    # First page: Create Contact
    path('', views.add_contact, name='home'),

    # Contact list page
    path('contacts/', views.home, name='contact_list'),

    path('contact/<int:contact_id>/', views.contact_detail, name='contact_detail'),

    path('edit/<int:contact_id>/', views.edit_contact, name='edit_contact'),

    path('delete/<int:contact_id>/', views.delete_contact, name='delete_contact'),
]
