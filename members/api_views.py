from rest_framework import generics
from .models import Member
from .serializers import MemberSerializer


# GET: Display all members
# POST: Create new member

class MemberListCreateAPI(generics.ListCreateAPIView):

    queryset = Member.objects.all().order_by('id')

    serializer_class = MemberSerializer


# GET: Display single member
# PUT: Update complete member
# PATCH: Update partial member
# DELETE: Delete member

class MemberDetailAPI(
    generics.RetrieveUpdateDestroyAPIView
):

    queryset = Member.objects.all()

    serializer_class = MemberSerializer