from django.contrib.auth import logout
from social_core.exceptions import AuthAlreadyAssociated
from social_django.models import UserSocialAuth
from django.contrib.auth import get_user_model

def associate_existing_user_by_email(strategy, details, backend, user=None, *args, **kwargs):
    # If an old user session exists, end it first to avoid conflict
    if user:
        logout(strategy.request)  # Force logout of previous user

    email = details.get('email')
    if not email:
        return

    # Allow Gmail accounts for testing/development
    # Comment out or modify this line to restrict domains
    # if not email.endswith('@cmrtc.ac.in'):
    #     return strategy.redirect('Login')

    uid = backend.get_user_id(details, response=kwargs.get('response'))
    User = get_user_model()

    try:
        existing_user = User.objects.get(email=email)

        existing_social = UserSocialAuth.objects.filter(uid=uid, provider=backend.name).first()
        if existing_social and existing_social.user != existing_user:
            raise AuthAlreadyAssociated("This Google account is already linked to another user.")

        return {'user': existing_user}

    except User.DoesNotExist:
        return

