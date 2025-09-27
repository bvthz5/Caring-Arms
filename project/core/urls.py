from django.urls import path
from . import views

urlpatterns = [
    # Common
    path("", views.handshake_video, name="handshake_video"),

    # User
    path("login/", views.login_page, name="login_page"),
    path("signup/", views.signup_page, name="signup_page"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("logout/", views.logout_view, name="logout_view"),
    path("change-password-user/", views.change_password_user, name="change_password_user"),
    path("help-request-user/<int:req_id>/", views.help_request_user, name="help_request_user"),

    # Admin
    path("admin-login/", views.admin_login, name="admin_login"),
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("admin-logout/", views.admin_logout, name="admin_logout"),
    path("add-organisation/", views.add_organisation, name="add_organisation"),
    path("organisation-list/", views.organisation_list, name="organisation_list"),
    path("add-community/", views.add_community, name="add_community"),
    path("community-list/", views.community_list, name="community_list"),

    # Organisation & Community
    path("org-commu-login/", views.org_commu_login, name="org_commu_login"),
    path("org-dashboard/", views.org_dashboard, name="org_dashboard"),
    path("com-dashboard/", views.com_dashboard, name="com_dashboard"),
    path("org-commu-logout/", views.org_commu_logout, name="org_commu_logout"),
    path("submit-requirement/", views.submit_requirement, name="submit_requirement"),
    path("change-password/", views.change_password, name="change_password"),
    path("help-request/<int:req_id>/", views.help_request, name="help_request"),
]
