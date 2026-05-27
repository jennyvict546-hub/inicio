from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Usuario


def login_view(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            if user.estado != 'activo':

                messages.error(
                    request,
                    'Usuario suspendido'
                )

                return redirect('login')

            login(request, user)

            # REDIRECCIONES POR ROL

            if user.rol == 'administrativo':
                return redirect('panel_admin')

            elif user.rol == 'alumno':
                return redirect('panel_alumno')

            elif user.rol == 'padre':
                return redirect('panel_padre')

            elif user.rol == 'directivo':
                return redirect('panel_directivo')

        else:

            messages.error(
                request,
                'Usuario o contraseña incorrectos'
            )

    return render(request, 'login.html')


# PANEL ADMINISTRADOR
def panel_admin(request):

    return render(
        request,
        'panel_admin.html'
    )


# PANEL ALUMNO
def panel_alumno(request):

    return render(
        request,
        'panel_alumno.html'
    )


# PANEL PADRE
def panel_padre(request):

    return render(
        request,
        'panel_padre.html'
    )


# PANEL DIRECTIVO
def panel_directivo(request):

    return render(
        request,
        'panel_directivo.html'
    )

@login_required
def crear_usuario(request):

    if request.user.rol != 'administrativo':
        return redirect('login')

    if request.method == 'POST':

        nombre = request.POST['nombre']
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirmar = request.POST['confirmar']
        rol = request.POST['rol']

        if password != confirmar:
            messages.error(request, 'Las contraseñas no coinciden')
            return redirect('crear_usuario')

        if Usuario.objects.filter(username=username).exists():
            messages.error(request, 'El usuario ya existe')
            return redirect('crear_usuario')

        usuario = Usuario.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=nombre,
            rol=rol
        )

        usuario.save()

        messages.success(request, 'Usuario creado correctamente')

        return redirect('crear_usuario')

    return render(request, 'crear_usuario.html')