from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from main.forms import LoginForm, RegisterForm


# страница пользователя
@login_required
def me(request):
    return render(request, 'main/profile.html', {'user': request.user})


# выход
def doLogout(request):
    logout(request)
    messages.info(request, 'Вы вышли из системы')
    return redirect('login')


# страница входа
def loginPage(request):
    # если пользователь уже авторизован - редирект на страницу профиля
    if request.user.is_authenticated:
        return redirect('me')

    form = LoginForm()

    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            user = authenticate(
                request,
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password']
            )
            if user is not None:
                login(request, user)
                messages.success(request, f'Добро пожаловать, {user.username}!')
                return redirect('me')
            else:
                form.add_error(None, 'Неверные данные!')

    return render(request, 'main/login.html', {'form': form})


# регистрация
def registerPage(request):
    # если пользователь уже авторизован - редирект на страницу профиля
    if request.user.is_authenticated:
        return redirect('me')

    form = RegisterForm()

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            # Автоматически логиним пользователя после регистрации
            login(request, user)
            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('me')
        else:
            messages.error(request, 'Исправьте ошибки в форме')

    return render(request, 'main/registration.html', {'form': form})