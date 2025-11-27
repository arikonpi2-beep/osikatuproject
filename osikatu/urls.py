from django.contrib import admin
from django.urls import path
from . import views

app_name = 'osikatu'

urlpatterns = [
    path('admin/',admin.site.urls),
    path('', views.IndexView.as_view(), name='index'),
    # path("blogpost/<int:pk>", views.BlogpostView.as_view(), name="blg_pst"),
    path("contact/",views.ContactView.as_view(), name= 'contact'),
    path('post/', views.CreatePostView.as_view(), name='post'),
    path('post_done/', views.PostSuccessView.as_view(), name='post_done'),
    path('photos/<int:category>', views.CategoryView.as_view(), name = 'photos_cat'),
    path('user-list/<int:user>', views.UserView.as_view(),name='user_list'),
    path('detail/<int:pk>',views.DetailView.as_view(),name='detail'),
    path('photo/<int:pk>/deleta/', views.PostDeleteView.as_view(),name='post_delete'),
    path('photo/<int:pk>/edit/', views.PostUpdateView.as_view(),name='post_edit'),
]