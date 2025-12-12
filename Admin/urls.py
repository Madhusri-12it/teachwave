from . import views
from django.urls import path

urlpatterns = [
    path('updateString/', views.updateString, name='updateString'),
    path('paymentsView/', views.paymentsView, name='paymentsView'),
    path('statusUpdate/', views.statusUpdate, name='statusUpdate'),
    path('listOfTutor/', views.view_tutors_list, name='listOfTutor'),
    path('acceptedTutor/', views.acceptedTutor, name='acceptedTutor'),


    path('pendingRequest/', views.pendingRequest, name='pendingRequest'),

    path('requestsPoint/', views.requestsPoint, name='requestsPoint'),
    path('sendRequest/', views.sendRequest, name='sendRequest'),

    path('admin_login', views.admin_login, name='admin_login'),
    path('', views.index, name='index'),
    path('tutor_view', views.tutor_view, name='tutor_view'),
    path('about', views.about, name='about'),
    path('register', views.register, name='register'),
    path('tutor', views.tutor, name='tutor'),
    path('login', views.login, name='login'),
    path('change_password', views.change_password, name='change_password'),
    path('custom_logout', views.custom_logout, name='custom_logout'),

    #admin module
    path('admin', views.admin, name='admin'),
    path('add_course', views.add_course, name='add_course'),
    path('view_course', views.view_course, name='view_course'),
    path('update_course/<str:cid>/', views.update_course, name='update_course'),
    path('delete_course/<int:id>/', views.delete_course, name='delete_course'),
    path('add_quiz', views.add_quiz, name='add_quiz'),
    path('view_results', views.view_results, name='view_results'),
    path('view_payment', views.view_payment, name='view_payment'),


    #user module
    path('home', views.home, name='home'),
    path('courses', views.courses, name='courses'),
    path('payment/<str:cid>/', views.payment, name='payment'),
    path('upi/<str:cid>/', views.upi, name='upi'),
    path('recommend', views.recommend, name='recommend'),
    path('get_quiz', views.get_quiz, name='get_quiz'),
    path('result', views.result, name='result'), 
   
]
