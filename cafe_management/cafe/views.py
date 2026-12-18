from django.shortcuts import render, redirect, get_object_or_404

from rest_framework import viewsets
from rest_framework.permissions import BasePermission, SAFE_METHODS

from .models import MenuItem
from .forms import MenuItemForm
from .serializers import MenuItemSerializer


# API Permission
class StaffWritePermission(BasePermission):

    def has_permission(self, request, view):

        if request.method in SAFE_METHODS:
            return True

        return bool(
            request.user and request.user.is_staff
        )


# REST API
class MenuItemViewSet(viewsets.ModelViewSet):

    queryset = MenuItem.objects.all().order_by('id')
    serializer_class = MenuItemSerializer
    permission_classes = [StaffWritePermission]


# READ
def menu_list(request):

    items = MenuItem.objects.all().order_by('id')

    return render(
        request,
        'cafe/menu_list.html',
        {'items': items}
    )


# CREATE

def menu_add(request):

    if request.method == 'POST':

        form = MenuItemForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('menu_list')

    else:
        form = MenuItemForm()

    return render(
        request,
        'cafe/menu_form.html',
        {'form': form}
    )


# UPDATE
def menu_edit(request, pk):

    item = get_object_or_404(MenuItem, pk=pk)

    if request.method == 'POST':

        form = MenuItemForm(
            request.POST,
            instance=item
        )

        if form.is_valid():
            form.save()
            return redirect('menu_list')

    else:
        form = MenuItemForm(instance=item)

    return render(
        request,
        'cafe/menu_form.html',
        {'form': form}
    )


# DELETE

def menu_delete(request, pk):

    item = get_object_or_404(MenuItem, pk=pk)

    if request.method == 'POST':

        item.delete()
        return redirect('menu_list')

    return render(
        request,
        'cafe/menu_delete.html',
        {'item': item}
    )