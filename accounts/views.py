from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from .forms import CaptchaTestForm
from django.shortcuts import render, redirect

from django.contrib.auth.models import User

from .models import UserProfile


from django.contrib.auth import authenticate, login


def login_view(request):
    if request.method == "POST":
        identifier = request.POST.get("identifier")
        password = request.POST.get("password")
        user_obj = None
        # USERNAME LOGIN
        try:
            user_obj = User.objects.get(
                username=identifier
            )
        except User.DoesNotExist:
            pass

        # MOBILE LOGIN
        if not user_obj:
            try:
                profile = UserProfile.objects.get(
                    mobile_number=identifier
                )
                user_obj = profile.user
            except UserProfile.DoesNotExist:
                pass

        # AUTHENTICATION
        if user_obj:
            user = authenticate(
                request,
                username=user_obj.username,
                password=password
            )
            if user:
                login(request, user)
                return redirect("home")
        return render(request, "login.html", {
            "error": "Invalid username/mobile or password"
        })
    return render(request, "login.html")


def register_view(request):
    captcha_form = CaptchaTestForm()
    if request.method == "POST":
        captcha_form = CaptchaTestForm(request.POST)
        if captcha_form.is_valid():
            username = request.POST.get("username")
            email = request.POST.get("email")
            mobile = request.POST.get("mobile_number")
            password1 = request.POST.get("password1")
            password2 = request.POST.get("password2")
            # PASSWORD CHECK
            if password1 != password2:
                return render(request, "register.html", {
                    "error": "Passwords do not match",
                    "captcha_form": captcha_form
                })
            # USERNAME EXISTS
            if User.objects.filter(username=username).exists():
                return render(request, "register.html", {
                    "error": "Username already exists",
                    "captcha_form": captcha_form
                })

            # EMAIL EXISTS
            if User.objects.filter(email=email).exists():
                return render(request, "register.html", {
                    "error": "Email already exists",
                    "captcha_form": captcha_form
                })

            # MOBILE EXISTS
            if UserProfile.objects.filter(mobile_number=mobile).exists():

                return render(request, "register.html", {
                    "error": "Mobile number already exists",
                    "captcha_form": captcha_form
                })

            # CREATE USER
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1
            )

            UserProfile.objects.create(
                user=user,
                mobile_number=mobile
            )
            login(request, user)

            return redirect("home")

        else:

            return render(request, "register.html", {
                "error": "Invalid captcha",
                "captcha_form": captcha_form
            })

    return render(request, "register.html", {
        "captcha_form": captcha_form
    })



