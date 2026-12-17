from django.test import TestCase
from rest_framework.test import APITestCase
from .models import Member
from .serializers import MemberSerializer


class MemberTest(TestCase):

    def setUp(self):
        self.member = Member.objects.create(
            name="Amit",
            age=21,
            city="Mumbai",
            membership_type="Cardio"
        )

    def test_member_name(self):
        self.assertEqual(self.member.name, "Amit")

    def test_member_age(self):
        self.assertEqual(self.member.age, 21)

    def test_member_city(self):
        self.assertEqual(self.member.city, "Mumbai")

    def test_membership_type(self):
        self.assertEqual(self.member.membership_type, "Cardio")

    def test_member_list(self):
        response = self.client.get('/gym/')
        self.assertEqual(response.status_code, 200)

    def test_add_member(self):
        self.client.post('/gym/add/', {
            'name': 'Rahul',
            'age': 23,
            'city': 'Pune',
            'membership_type': 'Yoga'
        })
        self.assertEqual(Member.objects.count(), 2)

    def test_update_member(self):
        self.client.post(f'/gym/edit/{self.member.id}/', {
            'name': 'Amit',
            'age': 22,
            'city': 'Mumbai',
            'membership_type': 'CrossFit'
        })

        self.member.refresh_from_db()
        self.assertEqual(self.member.age, 22)

    def test_delete_member(self):
        self.client.post(f'/gym/delete/{self.member.id}/')
        self.assertEqual(Member.objects.count(), 0)

    def test_serializer(self):
        serializer = MemberSerializer(self.member)
        self.assertEqual(serializer.data['name'], 'Amit')


class MemberAPITest(APITestCase):

    def setUp(self):
        self.member = Member.objects.create(
            name="Amit",
            age=21,
            city="Mumbai",
            membership_type="Cardio"
        )

    def test_api_get(self):
        response = self.client.get('/gym/api/members/')
        self.assertEqual(response.status_code, 200)

    def test_api_post(self):
        response = self.client.post('/gym/api/members/', {
            'name': 'Rahul',
            'age': 23,
            'city': 'Pune',
            'membership_type': 'Yoga'
        }, format='json')

        self.assertEqual(response.status_code, 201)

    def test_api_put(self):
        response = self.client.put(
            f'/gym/api/members/{self.member.id}/',
            {
                'name': 'Amit',
                'age': 22,
                'city': 'Mumbai',
                'membership_type': 'CrossFit'
            },
            format='json'
        )

        self.assertEqual(response.status_code, 200)

    def test_api_delete(self):
        response = self.client.delete(
            f'/gym/api/members/{self.member.id}/'
        )

        self.assertEqual(response.status_code, 204)