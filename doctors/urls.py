from django.urls import path
from .views import DoctorSearchView , DoctorCommentsView , DoctorListView ,AddCommentView , UpdateDocrorProfileView
from .views import DoctorLoginView , DoctorRegisterView

urlpatterns = [
     
      path('search/',
            DoctorSearchView.as_view()), 

      path('comment/add/',
            AddCommentView.as_view()),

      path('profile/update/'
           ,UpdateDocrorProfileView.as_view()),

      path('comments/',
           DoctorCommentsView.as_view()),

      path('',
           DoctorListView.as_view()),  

      path('register/',
           DoctorRegisterView.as_view()),

      path('login/',
           DoctorLoginView.as_view()),    

]