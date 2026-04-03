from django import forms
from .models import UserProfile,CustomUser

class SignUpForm(forms.ModelForm):
    password1 = forms.CharField(label="Password", widget=forms.PasswordInput)
    password2 = forms.CharField(label="Confirm Password", widget=forms.PasswordInput)

    class Meta:
        model = CustomUser
        fields = ("email",)

    def clean_password2(self):
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Passwords don't match")
        return password2

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
        return user

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['name','phone', 'aadhaar', 'address', 'id_proof', 'profile_picture']

class CompleteProfileForm(forms.ModelForm):
    id_proof = forms.FileField(required=True, help_text="Upload your ID proof (Aadhar, PAN, etc.)")

    class Meta:
        model = UserProfile
        fields = ['name', 'phone', 'address', 'aadhaar', 'id_proof']

    def clean_aadhaar(self):
        aadhaar = self.cleaned_data.get('aadhaar')
        if aadhaar:
            # Remove any spaces or hyphens
            aadhaar = ''.join(filter(str.isdigit, aadhaar))
            if len(aadhaar) != 12:
                raise forms.ValidationError("Aadhaar number must be exactly 12 digits.")
            # Basic checksum validation (Verhoeff algorithm would be more accurate)
            if not aadhaar.isdigit():
                raise forms.ValidationError("Aadhaar number must contain only digits.")
        return aadhaar

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if phone:
            # Remove any spaces or special characters
            phone = ''.join(filter(str.isdigit, phone))
            if len(phone) != 10:
                raise forms.ValidationError("Phone number must be exactly 10 digits.")
            if not phone.startswith(('6', '7', '8', '9')):
                raise forms.ValidationError("Phone number must start with 6, 7, 8, or 9.")
        return phone

class UserDetailUpdateForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['name', 'phone', 'address', 'id_proof', 'profile_picture']  # Remove 'email' from this list
    
    # Use the form's instance to access the user's email
    email = forms.EmailField()

    def __init__(self, *args, **kwargs):
        # Initialize the form with the user's current email
        user = kwargs.get('instance').user if 'instance' in kwargs else None
        if user:
            kwargs['initial'] = kwargs.get('initial', {})
            kwargs['initial']['email'] = user.email
        super().__init__(*args, **kwargs)

    def save(self, commit=True):
        # Save the changes for the user profile
        user = self.instance.user
        user.email = self.cleaned_data.get('email')
        user.save()

        return super().save(commit)
