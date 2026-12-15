# django se hum forms import kar rhe hai kuch built-in hoga
from django import forms
# same subfolder se models.py se Complaint class import kar rhe hai
from .models import Complaint

# forms.ModelForm: Creates a form using an existing Django model.
class ComplaintForm(forms.ModelForm) :

    # class Meta: Provides configuration for the form.
    class Meta :
        model = Complaint # this line specifies which model this form is connected to
        #fields: Specifies which model fields should appear in the form.
        # Student field form se hata diya hai kyunki logged-in student ki identity
        # session se server-side assign honi chahiye; isse user doosra student select nahi kar sakta.
        fields = ['title', 'description', 'category']



