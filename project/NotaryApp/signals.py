from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import CustomUser, UserProfile

@receiver(post_save, sender=CustomUser)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        # Create a profile when a new user is created
        UserProfile.objects.create(user=instance)
    else:
        # If the profile already exists, just save it to avoid missing profile errors
        instance.profile.save()
