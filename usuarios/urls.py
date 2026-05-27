from django.urls import path
from .views import *
from .views import login_view, crear_usuario


urlpatterns = [

    path('', login_view, name='login'),
    
    path('crear-usuario/', crear_usuario, name='crear_usuario'),

    path('panel-admin/', panel_admin, name='panel_admin'),

    path('panel-alumno/', panel_alumno, name='panel_alumno'),

    path('panel-padre/', panel_padre, name='panel_padre'),

    path('panel-directivo/', panel_directivo, name='panel_directivo'),

]