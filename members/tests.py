from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Member


class MemberAPITest(APITestCase):

    def setUp(self):

        self.member = Member.objects.create(
            name='Rahul',
            age=25,
            city='Mumbai',
            membership_type='Cardio'
        )

    def test_get_members(self):

        response = self.client.get(
            reverse('api_member_list')
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_create_member(self):

        data = {
            'name': 'Sumit',
            'age': 23,
            'city': 'Navi Mumbai',
            'membership_type': 'Personal Trainer'
        }

        response = self.client.post(
            reverse('api_member_list'),
            data,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

    def test_update_member(self):

        data = {
            'name': 'Rahul',
            'age': 26,
            'city': 'Panvel',
            'membership_type': 'Without Trainer'
        }

        response = self.client.put(
            reverse(
                'api_member_detail',
                args=[self.member.id]
            ),
            data,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_delete_member(self):

        response = self.client.delete(
            reverse(
                'api_member_detail',
                args=[self.member.id]
            )
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_204_NO_CONTENT
        )