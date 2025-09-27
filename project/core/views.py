from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.http import JsonResponse
from django.contrib.auth.hashers import make_password, check_password
from .models import Organisation, Community, Requirement, User

def handshake_video(request):
    return render(request, 'handshake_video.html')

# User Login Page
def login_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        
        try:
            user = User.objects.get(username=username)
            if check_password(password, user.password):
                request.session['user_id'] = user.id
                messages.success(request, f"Welcome back, {user.full_name}!")
                return redirect("dashboard")
            else:
                messages.error(request, "Invalid username or password")
        except User.DoesNotExist:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")

# User Signup Page
def signup_page(request):
    if request.method == "POST":
        full_name = request.POST.get('full_name')
        address = request.POST.get('address')
        phone_number = request.POST.get('phone_number')
        email = request.POST.get('email')
        country = request.POST.get('country')
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists() or User.objects.filter(email=email).exists():
            return JsonResponse({'exists': True})
            
        hashed_password = make_password(password)

        User.objects.create(
            full_name=full_name,
            address=address,
            phone_number=phone_number,
            email=email,
            country=country,
            username=username,
            password=hashed_password
        )
        return JsonResponse({'exists': False})

    return render(request, "signup.html")

# User Dashboard
def dashboard(request):
    if 'user_id' not in request.session:
        return redirect("login_page")
    
    try:
        user = User.objects.get(id=request.session['user_id'])
        
        fund_requests = Requirement.objects.filter(req_type="Fund")
        other_donations = Requirement.objects.filter(req_type="Other")
        
        context = {
            'user': user,
            'fund_requests': fund_requests,
            'other_donations': other_donations
        }
    except User.DoesNotExist:
        return redirect("logout_view")

    return render(request, "userdashboard.html", context)

# Logout
def logout_view(request):
    if 'user_id' in request.session:
        del request.session['user_id']
    logout(request)
    return redirect("login_page")

# Admin Login (custom)
def admin_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if username == "admin123" and password == "admin123":
            request.session["is_admin"] = True
            return redirect("admin_dashboard")
        else:
            messages.error(request, "Invalid Admin Credentials")

    return render(request, "admin_login.html")

# Admin Dashboard
def admin_dashboard(request):
    if not request.session.get("is_admin"):
        return redirect("admin_login")
    return render(request, "admin_dashboard.html")

# Admin Logout
def admin_logout(request):
    if 'is_admin' in request.session:
        del request.session['is_admin']
    messages.info(request, "You have been logged out.")
    return redirect("admin_login")

# Add Organisation
def add_organisation(request):
    if not request.session.get("is_admin"):
        return redirect("admin_login")

    if request.method == "POST":
        org_name = request.POST.get("org_name")
        address = request.POST.get("address")
        state = request.POST.get("state")
        district = request.POST.get("district")
        pincode = request.POST.get("pincode")
        phone_number = request.POST.get("phone_number")
        organisation_type = request.POST.get("organisation_type")
        email = request.POST.get("email")
        password = request.POST.get("password")
        account_number = request.POST.get("account_number")
        bank_name = request.POST.get("bank_name")
        branch = request.POST.get("branch")

        if Organisation.objects.filter(email=email).exists() or Community.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return render(request, "add_organisation.html")
        
        hashed_password = make_password(password)
        
        Organisation.objects.create(
            org_name=org_name,
            address=address,
            state=state,
            district=district,
            pincode=pincode,
            phone_number=phone_number,
            organisation_type=organisation_type,
            email=email,
            password=hashed_password,
            account_number=account_number,
            bank_name=bank_name,
            branch=branch,
            status="Not Verified"
        )
        messages.success(request, "Organisation successfully submitted!")
        return redirect("admin_dashboard")

    return render(request, "add_organisation.html")

# Organisation List View
def organisation_list(request):
    if not request.session.get("is_admin"):
        return redirect("admin_login")

    organisations = Organisation.objects.all()
    districts = [
        "Thiruvananthapuram", "Kollam", "Alappuzha", "Pathanamthitta",
        "Kottayam", "Idukki", "Ernakulam", "Thrissur",
        "Palakkad", "Malappuram", "Kozhikode", "Wayanad",
        "Kannur", "Kasaragod"
    ]

    district_filter = request.GET.get('district')
    if district_filter and district_filter != "all":
        organisations = organisations.filter(district=district_filter)

    search_query = request.GET.get('q')
    if search_query:
        organisations = organisations.filter(org_name__icontains=search_query)

    context = {
        'organisations': organisations,
        'districts': districts,
        'district_filter': district_filter,
        'search_query': search_query,
    }

    return render(request, "organisation_list.html", context)

# Add Community
def add_community(request):
    if not request.session.get("is_admin"):
        return redirect("admin_login")

    if request.method == "POST":
        commu_name = request.POST.get("commu_name")
        address = request.POST.get("address")
        state = request.POST.get("state")
        district = request.POST.get("district")
        pincode = request.POST.get("pincode")
        phone_number = request.POST.get("phone_number")
        under = request.POST.get("under")
        panch_or_munci = request.POST.get("panch_or_munci")
        email = request.POST.get("email")
        password = request.POST.get("password")
        account_number = request.POST.get("account_number")
        bank_name = request.POST.get("bank_name")
        branch = request.POST.get("branch")

        if Organisation.objects.filter(email=email).exists() or Community.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return render(request, "add_community.html")
        
        hashed_password = make_password(password)
        
        Community.objects.create(
            commu_name=commu_name,
            address=address,
            state=state,
            district=district,
            pincode=pincode,
            phone_number=phone_number,
            under=under,
            panch_or_munci=panch_or_munci,
            email=email,
            password=hashed_password,
            account_number=account_number,
            bank_name=bank_name,
            branch=branch,
            status="Not Verified"
        )
        messages.success(request, "Community successfully submitted!")
        return redirect("admin_dashboard")

    return render(request, "add_community.html")
    
# Community List View
def community_list(request):
    if not request.session.get("is_admin"):
        return redirect("admin_login")
    
    communities = Community.objects.all()
    districts = [
        "Thiruvananthapuram", "Kollam", "Alappuzha", "Pathanamthitta",
        "Kottayam", "Idukki", "Ernakulam", "Thrissur",
        "Palakkad", "Malappuram", "Kozhikode", "Wayanad",
        "Kannur", "Kasaragod"
    ]
    
    district_filter = request.GET.get('district')
    if district_filter and district_filter != "all":
        communities = communities.filter(district=district_filter)
        
    search_query = request.GET.get('q')
    if search_query:
        communities = communities.filter(commu_name__icontains=search_query)

    context = {
        'communities': communities,
        'districts': districts,
        'district_filter': district_filter,
        'search_query': search_query,
    }

    return render(request, "community_list.html", context)

# Organisation and Community Login View
def org_commu_login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        
        try:
            org = Organisation.objects.get(email=email)
            if check_password(password, org.password):
                request.session['user_name'] = org.org_name
                request.session['user_email'] = org.email
                request.session['user_type'] = 'organisation'
                messages.success(request, f"Logged in as Organisation: {org.org_name}")
                return redirect("org_dashboard")
            else:
                messages.error(request, "Invalid email or password")
        except Organisation.DoesNotExist:
            pass

        try:
            commu = Community.objects.get(email=email)
            if check_password(password, commu.password):
                request.session['user_name'] = commu.commu_name
                request.session['user_email'] = commu.email
                request.session['user_type'] = 'community'
                messages.success(request, f"Logged in as Community: {commu.commu_name}")
                return redirect("com_dashboard")
            else:
                messages.error(request, "Invalid email or password")
        except Community.DoesNotExist:
            pass

        messages.error(request, "Invalid email or password")
        
    return render(request, "org_commu_login.html")
    
# Organisation Dashboard
def org_dashboard(request):
    user_name = request.session.get('user_name')
    user_email = request.session.get('user_email')
    if not user_name:
        return redirect('org_commu_login')
    
    my_requests = Requirement.objects.filter(email=user_email)
    
    context = {
        'user_name': user_name,
        'my_requests': my_requests
    }
    return render(request, "org_dashboard.html", context)

# Community Dashboard
def com_dashboard(request):
    user_name = request.session.get('user_name')
    user_email = request.session.get('user_email')
    if not user_name:
        return redirect('org_commu_login')
        
    pending_requests = Requirement.objects.filter(req_type="Other", status="Pending")
    solved_requests = Requirement.objects.filter(req_type="Other", status="Solved")
    
    context = {
        'user_name': user_name,
        'pending_requests': pending_requests,
        'solved_requests': solved_requests,
    }
    return render(request, "com_dashboard.html", context)
    
def org_commu_logout(request):
    if 'user_name' in request.session:
        del request.session['user_name']
    if 'user_type' in request.session:
        del request.session['user_type']
    if 'user_email' in request.session:
        del request.session['user_email']
    messages.info(request, "You have been logged out.")
    return redirect('org_commu_login')

# New view to handle requirement submission
def submit_requirement(request):
    user_email = request.session.get('user_email')
    user_type = request.session.get('user_type')

    if not user_email or user_type not in ['organisation', 'community']:
        messages.error(request, "You must be logged in to submit a requirement.")
        return redirect('org_commu_login')

    if request.method == "POST":
        req_type = request.POST.get('req_type')
        how_much = request.POST.get('how_much')
        purpose = request.POST.get('purpose')
        
        Requirement.objects.create(
            req_type=req_type,
            how_much=how_much,
            purpose=purpose,
            email=user_email
        )
        messages.success(request, "Your requirement has been submitted successfully!")
        if user_type == 'organisation':
            return redirect('org_dashboard')
        else:
            return redirect('com_dashboard')
    
    messages.error(request, "Invalid request method.")
    return redirect('org_commu_login')

# Change Password (Organisation & Community)
def change_password(request):
    user_email = request.session.get('user_email')
    user_type = request.session.get('user_type')

    if not user_email:
        messages.error(request, "You are not logged in.")
        return redirect('org_commu_login')

    if request.method == "POST":
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        re_new_password = request.POST.get('re_new_password')

        if new_password != re_new_password:
            messages.error(request, "New passwords do not match.")
            if user_type == 'organisation':
                return redirect('org_dashboard')
            else:
                return redirect('com_dashboard')

        if user_type == 'organisation':
            try:
                org = Organisation.objects.get(email=user_email)
                if check_password(current_password, org.password):
                    org.password = make_password(new_password)
                    org.save()
                    messages.success(request, "Password changed successfully!")
                    return redirect('org_commu_logout')
                else:
                    messages.error(request, "Incorrect current password.")
            except Organisation.DoesNotExist:
                messages.error(request, "Incorrect current password.")
        elif user_type == 'community':
            try:
                commu = Community.objects.get(email=user_email)
                if check_password(current_password, commu.password):
                    commu.password = make_password(new_password)
                    commu.save()
                    messages.success(request, "Password changed successfully!")
                    return redirect('org_commu_logout')
                else:
                    messages.error(request, "Incorrect current password.")
            except Community.DoesNotExist:
                messages.error(request, "Incorrect current password.")
        
        if user_type == 'organisation':
            return redirect('org_dashboard')
        else:
            return redirect('com_dashboard')

    if user_type == 'organisation':
        return redirect('org_dashboard')
    else:
        return redirect('com_dashboard')

# 🔹 New: Change Password for Users
def change_password_user(request):
    if 'user_id' not in request.session:
        messages.error(request, "You are not logged in.")
        return redirect('login_page')

    if request.method == "POST":
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        re_new_password = request.POST.get('re_new_password')

        if new_password != re_new_password:
            messages.error(request, "New passwords do not match.")
            return redirect('dashboard')

        try:
            user = User.objects.get(id=request.session['user_id'])
            if check_password(current_password, user.password):
                user.password = make_password(new_password)
                user.save()
                messages.success(request, "Password changed successfully! Please log in again.")
                return redirect('logout_view')
            else:
                messages.error(request, "Incorrect current password.")
        except User.DoesNotExist:
            messages.error(request, "User not found.")
        return redirect('dashboard')

    return redirect('dashboard')

def help_request(request, req_id):
    if request.session.get('user_type') != 'community':
        messages.error(request, "You are not authorized to view this page.")
        return redirect('com_dashboard')

    req = get_object_or_404(Requirement, id=req_id)
    org_email = req.email
    
    req.status = "Solved"
    req.save()

    details = None
    try:
        details = Organisation.objects.get(email=org_email)
    except Organisation.DoesNotExist:
        try:
            details = Community.objects.get(email=org_email)
        except Community.DoesNotExist:
            details = None

    context = {
        'req': req,
        'details': details,
    }
    return render(request, 'help_request_details.html', context)

def help_request_user(request, req_id):
    if 'user_id' not in request.session:
        messages.error(request, "You must be logged in to help with a request.")
        return redirect('login_page')

    req = get_object_or_404(Requirement, id=req_id)
    org_email = req.email

    req.status = "Solved"
    req.save()

    details = None
    try:
        details = Organisation.objects.get(email=org_email)
    except Organisation.DoesNotExist:
        try:
            details = Community.objects.get(email=org_email)
        except Community.DoesNotExist:
            details = None

    context = {
        'req': req,
        'details': details,
    }
    return render(request, 'help_request_details.html', context)
