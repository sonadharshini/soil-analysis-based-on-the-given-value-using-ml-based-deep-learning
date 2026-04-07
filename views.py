from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView, PasswordResetView, PasswordChangeView
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.views import View
from django.contrib.auth.decorators import login_required 
from django.contrib.auth import logout as auth_logout
import numpy as np
import joblib
from .forms import RegisterForm, LoginForm, UpdateUserForm, UpdateProfileForm
from .models import UserPredictModel
from .forms import UserPredictDataForm



def home(request):
    return render(request, 'users/home.html')

@login_required(login_url='users-register')


def index(request):
    return render(request, 'app/index.html')

class RegisterView(View):
    form_class = RegisterForm
    initial = {'key': 'value'}
    template_name = 'users/register.html'

    def dispatch(self, request, *args, **kwargs):
        # will redirect to the home page if a user tries to access the register page while logged in
        if request.user.is_authenticated:
            return redirect(to='/')

        # else process dispatch as it otherwise normally would
        return super(RegisterView, self).dispatch(request, *args, **kwargs)

    def get(self, request, *args, **kwargs):
        form = self.form_class(initial=self.initial)
        return render(request, self.template_name, {'form': form})

    def post(self, request, *args, **kwargs):
        form = self.form_class(request.POST)

        if form.is_valid():
            form.save()

            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}')

            return redirect(to='login')

        return render(request, self.template_name, {'form': form})


# Class based view that extends from the built in login view to add a remember me functionality

class CustomLoginView(LoginView):
    form_class = LoginForm

    def form_valid(self, form):
        remember_me = form.cleaned_data.get('remember_me')

        if not remember_me:
            # set session expiry to 0 seconds. So it will automatically close the session after the browser is closed.
            self.request.session.set_expiry(0)

            # Set session as modified to force data updates/cookie to be saved.
            self.request.session.modified = True

        # else browser session will be as long as the session cookie time "SESSION_COOKIE_AGE" defined in settings.py
        return super(CustomLoginView, self).form_valid(form)


class ResetPasswordView(SuccessMessageMixin, PasswordResetView):
    template_name = 'users/password_reset.html'
    email_template_name = 'users/password_reset_email.html'
    subject_template_name = 'users/password_reset_subject'
    success_message = "We've emailed you instructions for setting your password, " \
                      "if an account exists with the email you entered. You should receive them shortly." \
                      " If you don't receive an email, " \
                      "please make sure you've entered the address you registered with, and check your spam folder."
    success_url = reverse_lazy('users-home')


class ChangePasswordView(SuccessMessageMixin, PasswordChangeView):
    template_name = 'users/change_password.html'
    success_message = "Successfully Changed Your Password"
    success_url = reverse_lazy('users-home')


@login_required
def profile(request):
    if request.method == 'POST':
        user_form = UpdateUserForm(request.POST, instance=request.user)
        profile_form = UpdateProfileForm(request.POST, request.FILES, instance=request.user.profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Your profile is updated successfully')
            return redirect(to='users-profile')
    else:
        user_form = UpdateUserForm(instance=request.user)
        profile_form = UpdateProfileForm(instance=request.user.profile)

    return render(request, 'users/profile.html', {'user_form': user_form, 'profile_form': profile_form})
import numpy as np
import joblib
from django.shortcuts import render
from .forms import UserPredictDataForm

# Load your single model
Model = joblib.load('users/soil.pkl')

def Deploy_8(request):
    if request.method == 'POST':
        form = UserPredictDataForm(request.POST)

        if form.is_valid():

            Soil_pH = form.cleaned_data['Soil_pH']
            Soil_Organic_Carbon = form.cleaned_data['Soil_Organic_Carbon']
            Cation_Exchange_Capacity = form.cleaned_data['Cation_Exchange_Capacity']
            Electrical_Conductivity = form.cleaned_data['Electrical_Conductivity']
            Soil_Bulk_Density = form.cleaned_data['Soil_Bulk_Density']
            Soil_Moisture_Content = form.cleaned_data['Soil_Moisture_Content']
            Biochar_Application_Rate = form.cleaned_data['Biochar_Application_Rate']
            Biochar_Feedstock_Type = float(form.cleaned_data['Biochar_Feedstock_Type'])
            Fertilizer_Name = float(form.cleaned_data['Fertilizer_Name'])

            Temperature = form.cleaned_data['Temperature']
            Humidity = form.cleaned_data['Humidity']
            features = np.array([[Soil_pH, Soil_Organic_Carbon, Cation_Exchange_Capacity,
                                  Electrical_Conductivity, Soil_Bulk_Density, Soil_Moisture_Content,
                                  Biochar_Application_Rate, Biochar_Feedstock_Type, Fertilizer_Name,
                                  Temperature, Humidity]])

            prediction = Model.predict(features)[0]
            print(prediction)
            instance = form.save(commit=False)
            instance.Soil_Health_Improvement = prediction
            instance.save()

            return render(request, 'app/output1.html', {'prediction_text': prediction})

    else:
        form = UserPredictDataForm()

    return render(request, 'app/deploy_8.html', {'form': form})



def Metrics_report(request):
    return render(request,'app/Metrics_report.html')

def Crop(request):
    data = UserPredictModel.objects.all()
    return render(request, 'app/crop_db.html', {'data': data})



from django.contrib.auth import authenticate, login,logout
from django.contrib import messages
import numpy as np

from tensorflow import keras
from PIL import Image, ImageOps
from . import forms
import joblib
from . models import UserPredictModel

    















def logout_view(request):  
    auth_logout(request)
    return redirect('/')


from .forms import weatherDataForm
 
from .models import FatModel


Model3 = joblib.load('users/ferti.pkl')
def  Deploy_10(request):
    if request.method == 'POST':
        fields = ['Soil_color', 'Nitrogen', 'Phosphorus', 'Potassium', 'pH',
    'Rainfall', 'Temperature', 'Crop']
        
        form = weatherDataForm(request.POST)
        features = []
        for i in fields:
            info = float(request.POST[i])
            features.append(info)
           
        Final_features = [np.array(features, dtype=int)]
        
        prediction = Model3.predict(Final_features)
        actual_output = prediction[0]
        print(actual_output)

        if actual_output == 0:
            actual_output = '10:10:10 NPK'
            
        elif actual_output == 1:
            actual_output = '10:26:26 NPK'
            
        elif actual_output == 2:
            actual_output = '12:32:16 NPK'
            
        elif actual_output == 3:
            actual_output = '13:32:26 NPK'
            
        elif actual_output == 4:
            actual_output = '18:46:00 NPK'
            
        elif actual_output == 5:
            actual_output = '19:19:19 NPK'
            
        elif actual_output == 6:
            actual_output = '20:20:20 NPK'
            
        elif actual_output == 7:
            actual_output = '50:26:26 NPK'
            
        elif actual_output == 8:
            actual_output = 'Ammonium Sulphate'
            
        elif actual_output == 9:
            actual_output = 'Chilated Micronutrient'
            
        elif actual_output == 10:
            actual_output = 'DAP'
            
        elif actual_output == 11:
            actual_output = 'Ferrous Sulphate'
            
        elif actual_output == 12:
            actual_output = 'Hydrated Lime'

        elif actual_output == 13:
            actual_output = 'MOP'
            
        elif actual_output == 14:
            actual_output = 'Magnesium Sulphate'
            
        elif actual_output == 15:
            actual_output = 'SSP'
            
        elif actual_output == 16:
            actual_output = 'Sulphur'
            
        elif actual_output == 17:
            actual_output = 'Urea'

        elif actual_output == 18:
            actual_output = 'White Potash'
            
     

        print(features)
        print(actual_output)
        
           
        # data = FatModel.objects.latest('id')
        # data.actual_output = actual_output
        # data.save()
        instance = form.save(commit=False)
        instance.actual_output = actual_output
        instance.save()
        return render(request, 'app/weather_result.html', {'form':form, 'prediction_text':actual_output})
    else:
        print('Else working')
        form = weatherDataForm(request.POST)    
    return render(request, 'app/weather.html', {'form':form})




def weather_db(request):
    data = FatModel.objects.all()
    return render(request, 'app/weather_db.html', {'data': data})
from .models import Profile

def profile_list(request):
    # Fetch all profile objects from the database
    profiles = Profile.objects.all()
    
    # Pass the profiles data to the template
    return render(request, 'app/profile_list.html', {'profiles': profiles})


 
def map_page(request):
    return render(request, 'app/map.html')