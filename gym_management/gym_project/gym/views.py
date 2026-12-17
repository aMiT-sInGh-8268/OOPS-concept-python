from django.shortcuts import render, redirect, get_object_or_404
from rest_framework import viewsets
from .models import Member
from .forms import MemberForm
from .serializers import MemberSerializer


# Display members
def member_list(request):
    members = Member.objects.all()
    return render(request, 'gym/member_list.html', {
        'members': members
    })


# Add member
def member_create(request):
    form = MemberForm(request.POST if request.method == 'POST' else None)

    if form.is_valid():
        form.save()
        return redirect('member_list')

    return render(request, 'gym/member_form.html', {
        'form': form
    })


# Update member
def member_update(request, id):
    member = get_object_or_404(Member, id=id)

    form = MemberForm(
        request.POST if request.method == 'POST' else None,
        instance=member
    )

    if form.is_valid():
        form.save()
        return redirect('member_list')

    return render(request, 'gym/member_form.html', {
        'form': form
    })


# Delete member
def member_delete(request, id):
    member = get_object_or_404(Member, id=id)

    if request.method == 'POST':
        member.delete()
        return redirect('member_list')

    return render(request, 'gym/member_delete.html', {
        'member': member
    })


# REST API
class MemberViewSet(viewsets.ModelViewSet):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer
    