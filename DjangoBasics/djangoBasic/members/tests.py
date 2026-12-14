from django.test import TestCase
from django.urls import reverse

from .models import Member


class MemberListViewTests(TestCase):
    def test_lists_at_most_five_members(self):
        Member.objects.bulk_create(
            [
                Member(firstname=f"First{i}", lastname="Member")
                for i in range(6)
            ]
        )

        response = self.client.get(reverse("member_list"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "members/member_list.html")
        self.assertContains(response, "<li>", count=5)
        self.assertNotContains(response, "First5")
