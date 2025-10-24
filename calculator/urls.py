from django.urls import path
from.import views
urlpatterns=[
    path('',views.addition),
    path('generate/',views.table),
]