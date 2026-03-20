# from django import forms
# from .models import Livestock, Crop, Worker

# class LivestockForm(forms.ModelForm):
#     class Meta:
#         model = Livestock
#         fields = '__all__'


# class CropForm(forms.ModelForm):
#     class Meta:
#         model = Crop
#         fields = '__all__'


# class WorkerForm(forms.ModelForm):
#     class Meta:
#         model = Worker
#         fields = '__all__'


from django import forms
from .models import Livestock, Crop, Worker

class LivestockForm(forms.ModelForm):
    class Meta:
        model = Livestock
        fields = '__all__'


class CropForm(forms.ModelForm):
    class Meta:
        model = Crop
        fields = '__all__'


class WorkerForm(forms.ModelForm):
    class Meta:
        model = Worker
        fields = '__all__'