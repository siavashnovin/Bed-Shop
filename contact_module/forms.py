from django import forms
from .models import ContactUs

class ContactUsForm(forms.Form):
    fullname = forms.CharField(
        label='نام و نام خانوادگی :',
        max_length=50,
        error_messages={
            'required': 'لطفا نام و نام خانوادگی خود را وارد کنید',
            'max_length': 'نام و نام خانوادگی نمی تواند بیشتر از 50 کاراکتر باشد'
        },
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'نام و نام خانوادگی'
        })
    )
    email = forms.EmailField(
        label='ایمیل :',
        max_length=200,
        error_messages={
            'required': 'لطفا ایمیل خود را وارد کنید',
            'max_length': 'ایمیل نمی تواند بیشتر از 100 کاراکتر باشد'
        },
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'ایمیل'
        })
    )
    title = forms.CharField(
        label='موضوع :',
        max_length=300,
        error_messages={
            'required': 'لطفا موضوع خود را وارد کنید',
            'max_length': 'موضوع شما بیشتر از 300 کاراکتر است!',
        },
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'موضوع'
        })
    )
    message = forms.CharField(
        label='متن درخواست :',
        max_length=1500,
        error_messages={
            'required': 'لطفا متن درخواست خود را وارد کنید '
        },
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'متن درخواست',
            'id': 'message'
        })
    )

class ContactUsModelForm(forms.ModelForm):
    class Meta:
        model = ContactUs
        fields = ['fullname', 'email', 'title', 'message']
        # exclude = ('created_date')
        widgets = {
            'fullname': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'نام و نام خانوادگی'
            }),
            'email' : forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'ایمیل'
            }),
            'title' : forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'موضوع'
            }),
            'message' : forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'متن درخواست',
            'id': 'message'
            })
        }
        labels = {
            'fullname': 'نام و نام خانوادگی:',
            'email' :'ایمیل:',
            "title":'موضوع:',
            "message":'متن درخواست:'
        }
        error_messages = {
            'fullname':{
                'required': 'لطفا نام و نام خانوادگی خود را وارد کنید',
                'max_length': 'نام و نام خانوادگی نمی تواند بیشتر از 50 کاراکتر باشد'
            },
            'email' :{
                'required': 'لطفا ایمیل خود را وارد کنید',
                'max_length': 'ایمیل نمی تواند بیشتر از 100 کاراکتر باشد'
            },
            "title": {
                'required': 'لطفا موضوع خود را وارد کنید',
                'max_length': 'موضوع شما بیشتر از 300 کاراکتر است!',
            },
            "message": {
                'required': 'لطفا متن درخواست خود را وارد کنید '
            }
        }