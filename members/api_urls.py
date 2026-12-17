from django.urls import path
from .api_views import (
    MemberListCreateAPI,
    MemberDetailAPI
)


urlpatterns = [

    path(
        'members/',
        MemberListCreateAPI.as_view(),
        name='api_member_list'
    ),

    path(
        'members/<int:pk>/',
        MemberDetailAPI.as_view(),
        name='api_member_detail'
    ),

]