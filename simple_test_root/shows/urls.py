from django.urls import path
from . import views
from .views import vote_show

urlpatterns = [
    # Show urls
    path('', views.ShowListView.as_view(), name='show_list'),
    path('<int:pk>/', views.ShowDetailView.as_view(), name='show_detail'),
    path('create/', views.ShowCreateView.as_view(), name='show_create'),
    path('<int:pk>/update/', views.ShowUpdateView.as_view(), name='show_update'),
    path('<int:pk>/delete/', views.ShowDeleteView.as_view(), name='show_delete'),

    # Review urlss
    path('<int:show_pk>/review/create/', views.ReviewCreateView.as_view(), name='review_create'),
    path('<int:show_pk>/review/<int:pk>/update/', views.ReviewUpdateView.as_view(), name='review_update'),
    path('<int:show_pk>/review/<int:pk>/delete/', views.ReviewDeleteView.as_view(), name='review_delete'),

    path('<int:pk>/vote/', vote_show, name='vote_show')
]
