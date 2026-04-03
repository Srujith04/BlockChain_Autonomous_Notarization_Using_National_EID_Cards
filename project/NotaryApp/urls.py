from django.contrib.auth import views as auth_views
from django.urls import path, include
from . import views 
from django.conf import settings
from django.conf.urls.static import static
from .views import logout_view

urlpatterns = [
    # Public pages
    path("", views.index, name="index"),
    path("index.html", views.index, name="index"),

    # User Authentication
    path("Login.html", views.Login, name="Login"),
    path("LoginAction", views.LoginAction, name="LoginAction"),
    path("Signup.html", views.Signup, name="Signup"),
    path("SignupAction", views.SignupAction, name="SignupAction"),
    path("complete-profile/", views.complete_profile, name="complete_profile"),
    path('logout/', logout_view, name='logout'),

    # Verifier Authentication
    path("VerifierLogin.html", views.VerifierLogin, name="VerifierLogin"),
    path("VerifierLoginAction", views.VerifierLoginAction, name="VerifierLoginAction"),

    # Notary Actions
    path("AddNotary", views.AddNotary, name="AddNotary"),
    path("AddNotaryAction", views.AddNotaryAction, name="AddNotaryAction"),
    path("DeleteNotary", views.DeleteNotary, name="DeleteNotary"),
    path("DeleteNotaryAction", views.DeleteNotaryAction, name="DeleteNotaryAction"),
    path("ViewNotary", views.ViewNotary, name="ViewNotary"),
    path("delete/<int:doc_id>/", views.delete_doc, name="delete_doc"),

    # Notary Verification
    path("submit-verification/", views.submit_for_verification, name="SubmitForVerification"),
    path("VerifyNotary", views.VerifyNotary, name="VerifyNotary"),
    path("VerifyNotaryAction", views.VerifyNotaryAction, name="VerifyNotaryAction"),
    path("verify-record-request/", views.verify_record_request, name="verify_record_request"),
    path("verify_uploaded/<int:doc_id>/", views.verify_uploaded_document, name="verify_uploaded_document"),
    path("reject_uploaded/<int:doc_id>/", views.reject_uploaded_document, name="reject_uploaded_document"),
    path("submit_verification/", views.submit_for_verification, name="SubmitForVerification"),
    path('get-documents/', views.get_user_documents, name='get_user_documents'),

    # Dashboard and Profile 
    path('profile/', views.profile_view, name='profile'), 
    path("dashboard/", views.dashboard, name="dashboard"),
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path('dashboard/total-notaries-json/', views.user_total_notaries_json, name='user_total_notaries_json'),
    path('dashboard/verified-notaries-json/', views.user_verified_notaries_json, name='user_verified_notaries_json'),
    path('dashboard/pending-notaries-json/', views.user_pending_notaries_json, name='user_pending_notaries_json'),

    # Social Auth
    # path("auth/", include("social_django.urls", namespace="social")),  # Temporarily disabled
    path("chat/", views.chat_proxy, name="chat_proxy"),

    # Custom Password Reset (Modal Form)
    path("reset-password/", views.reset_password_action, name="reset_password_action"),

    # Django Built-in Password Reset Views
    path("password_reset/", auth_views.PasswordResetView.as_view(template_name="password_reset_form.html"), name="password_reset"),
    path("password_reset/done/", auth_views.PasswordResetDoneView.as_view(template_name="password_reset_done.html"), name="password_reset_done"),
    path("reset/<uidb64>/<token>/", auth_views.PasswordResetConfirmView.as_view(template_name="password_reset_confirm.html"), name="password_reset_confirm"),
    path("reset/done/", auth_views.PasswordResetCompleteView.as_view(template_name="password_reset_complete.html"), name="password_reset_complete"),
    
    # Admin View
    path("all-users/", views.all_users, name="all_users"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
