from django.urls import path
from .views import RegisterView , LoginView , AddFavoriteDoctorView , UpdateProfileView ,LogoutView

urlpatterns = [
    
      path('register/',
          RegisterView.as_view(),name='register') ,

      path('login/',
          LoginView.as_view()),

      path('favorite/add/',
          AddFavoriteDoctorView.as_view()),  

      path('profile/update/',
            UpdateProfileView.as_view()),    

      path('logout/',
            LogoutView.as_view()),

]

