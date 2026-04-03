from django.contrib.auth import get_user_model
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils import timezone
from django.conf import settings

# Custom user manager
class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Email is required')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if not extra_fields.get('is_staff'):
            raise ValueError('Superuser must have is_staff=True.')
        if not extra_fields.get('is_superuser'):
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(email, password, **extra_fields)

# Custom user model with email as username
class CustomUser(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(default=timezone.now)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    def __str__(self):
        return self.email

# User profile model linked to custom user
class UserProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    aadhaar = models.CharField(max_length=12)
    id_proof = models.FileField(upload_to='id_proofs/', blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.email}'s profile"

class Activity(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    date = models.DateField()
    activity_count = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.user.email} - {self.date}: {self.activity_count}"

User = get_user_model()


class Document(models.Model):
    STATUS_CHOICES = [
        ('Notarized', 'Notarized'),
        ('Verified', 'Verified'),
        ('Pending', 'Pending'),
        ('Rejected', 'Rejected'),
    ]

    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='documents')
    file = models.FileField(upload_to='documents/')
    pin = models.CharField(max_length=10)
    file_hash = models.CharField(max_length=128, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Notarized')
    timestamp = models.DateTimeField(auto_now_add=True)
    is_verification_request = models.BooleanField(default=False)

    class Meta:
        ordering = ['-timestamp']
        verbose_name = "Document"
        verbose_name_plural = "Documents"

    def __str__(self):
        return f"{self.user.email} - {self.status} - {self.file.name}"
class VerificationRequest(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    document = models.ForeignKey(Document, on_delete=models.CASCADE, null=True, blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='Pending')  # e.g., Pending, Verified, Rejected
    verifier = models.ForeignKey('Verifier', null=True, blank=True, on_delete=models.SET_NULL)
    response_at = models.DateTimeField(null=True, blank=True)

class Verifier(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='verifier_profile')
    # You can add extra fields if needed, like organization, license number, etc.
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.email

