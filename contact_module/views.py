from django.shortcuts import render, redirect
from django.views import View

from site_module.models import SiteSetting
from .forms import ContactUsForm, ContactUsModelForm
from .models import ContactUs
from django.views.generic.edit import FormView,CreateView

class ContactUsView(CreateView):
    form_class = ContactUsModelForm
    template_name = 'contact_module/contact_us_page.html'
    success_url = '/contact-us/'
    def get_context_data(self,*args ,**kwargs):
        context= super().get_context_data(*args ,**kwargs)
        site_setting= SiteSetting.objects.filter(is_main_setting=True).first()
        context['site_setting'] = site_setting

        return context