
from datetime import date, timedelta

from django import forms
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q

from .models import Contact


# Form is kept inside views.py (no separate forms.py needed)
class ContactForm(forms.ModelForm):

    class Meta:
        model = Contact
        fields = [
            'name',
            'middle_name',
            'last_name',
            'date_of_birth',
            'email',
            'phone',
            'company',
            'company_mail',
            'flag_tag',
        ]

        widgets = {
            'date_of_birth': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }


def get_birthday_info(dob):

    today = date.today()

    next_birthday = dob.replace(year=today.year)

    if next_birthday < today:
        next_birthday = dob.replace(year=today.year + 1)

    remaining_days = (next_birthday - today).days

    if remaining_days == 0:
        message = "🎉 Happy Birthday!"

    elif remaining_days <= 30:
        message = "🎂 Birthday is approaching!"

    elif remaining_days <= 50:
        message = "🎁 Birthday is getting closer!"

    elif remaining_days <= 100:
        message = "🎈 Birthday is coming soon!"

    else:
        message = "Your birthday is still some time away."

    return {
        'remaining_days': remaining_days,
        'message': message,
    }


def home(request):
    
    contacts = Contact.objects.all().order_by('name')

    search = request.GET.get('search', '').strip()
    category = request.GET.get('category', '')

    if search:
        contacts = contacts.filter(
            Q(name__icontains=search) |
            Q(middle_name__icontains=search) |
            Q(last_name__icontains=search) |
            Q(phone__icontains=search) |
            Q(email__icontains=search) |
            Q(company__icontains=search)
        )

    if category:
        contacts = contacts.filter(flag_tag=category)

    return render(request, 'contact/home.html', {
        'contacts': contacts,
        'search': search,
        'category': category,
        'categories': Contact.CATEGORY_CHOICES,
    })
def add_contact(request):

    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Contact added successfully!')
            return redirect('contact_list')

    else:
        form = ContactForm()

    return render(request, 'contact/add_contact.html', {
        'form': form
    })



def contact_detail(request, contact_id):

    contact = get_object_or_404(Contact, id=contact_id)

    birthday = get_birthday_info(contact.date_of_birth)

    return render(request, 'contact/contact_detail.html', {
        'contact': contact,
        'birthday': birthday,
    })


def edit_contact(request, contact_id):

    contact = get_object_or_404(Contact, id=contact_id)

    if request.method == 'POST':
        form = ContactForm(request.POST, instance=contact)

        if form.is_valid():
            form.save()
            messages.success(request, 'Contact updated successfully!')
            return redirect('contact_detail', contact_id=contact.id)

    else:
        form = ContactForm(instance=contact)

    return render(request, 'contact/edit_contact.html', {
        'form': form,
        'contact': contact,
    })


def delete_contact(request, contact_id):

    contact = get_object_or_404(Contact, id=contact_id)

    if request.method == 'POST':
        contact.delete()
        messages.success(request, 'Contact deleted successfully!')
        return redirect('home')

    return render(request, 'contact/delete_contact.html', {
        'contact': contact
    })
