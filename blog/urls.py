from django.urls import path
from . import views
urlpatterns = [
    path('',views.home,name='home'),
    path('update/<int:pk>',views.updateblog, name='update'),
    path('postdel/<int:pk>', views.postdel, name='postdel'),
    path('post/<int:pk>', views.singlepost, name='singlepost'),
    path('register/',views.register, name='register'),
]
