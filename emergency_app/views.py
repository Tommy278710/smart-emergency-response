from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EmergencyReportForm, RegisterForm
from .models import EmergencyReport, UserProfile
from .nigeria_locations import NIGERIA_LOCATIONS


def home(request):
    return render(request, "home.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("dashboard")

    return render(request, "login.html")


def logout_view(request):
    if request.method == "POST":
        logout(request)
    return redirect("home")


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            data = form.cleaned_data

            try:
                with transaction.atomic():
                    user = User.objects.create_user(
                        username=data["username"],
                        email=data["email"],
                        password=data["password"]
                    )

                    UserProfile.objects.create(
                        user=user,
                        full_name=data["full_name"],
                        phone_number=data["phone_number"],
                        state=data["state"],
                        lga=data["lga"]
                    )

                return redirect("login")
            except Exception:
                form.add_error(
                    None,
                    "Registration could not be completed. Please try again."
                )
    else:
        form = RegisterForm()

    return render(
        request,
        "register.html",
        {
            "form": form,
            "states_data": NIGERIA_LOCATIONS,
        }
    )


@login_required
def dashboard(request):
    reports = EmergencyReport.objects.filter(user=request.user)

    context = {
        "total_reports": reports.count(),
        "pending_reports": reports.filter(status="Pending").count(),
        "resolved_reports": reports.filter(status="Resolved").count(),
        "in_progress_reports": reports.filter(status="In Progress").count(),
    }

    return render(request, "dashboard.html", context)


@login_required
def report_emergency(request):
    if request.method == "POST":
        form = EmergencyReportForm(request.POST)

        if form.is_valid():
            report = form.save(commit=False)
            report.user = request.user
            report.latitude = request.POST.get("latitude") or None
            report.longitude = request.POST.get("longitude") or None
            report.save()
            return redirect("my_reports")
    else:
        form = EmergencyReportForm()

    return render(
        request,
        "report_emergency.html",
        {
            "form": form,
            "states_data": NIGERIA_LOCATIONS,
        }
    )


@login_required
def my_reports(request):
    reports = EmergencyReport.objects.filter(
        user=request.user
    ).order_by("-created_at")

    return render(
        request,
        "my_reports.html",
        {"reports": reports}
    )


@login_required
def profile(request):
    user_profile = UserProfile.objects.filter(
        user=request.user
    ).first()

    return render(
        request,
        "profile.html",
        {"profile": user_profile}
    )


@login_required
def report_detail(request, report_id):
    report = get_object_or_404(
        EmergencyReport,
        id=report_id,
        user=request.user
    )

    return render(
        request,
        "report_detail.html",
        {"report": report}
    )


@login_required
def emergency_contacts(request):
    return render(request, "emergency_contacts.html")


@login_required
def response_guidelines(request):
    return render(request, "response_guidelines.html")


@login_required
def track_dispatch(request):
    report = None

    if request.method == "POST":
        tracking_id = request.POST.get("tracking_id", "").strip()
        report = EmergencyReport.objects.filter(
            tracking_id=tracking_id,
            user=request.user
        ).first()

    return render(
        request,
        "track_dispatch.html",
        {"report": report}
    )
