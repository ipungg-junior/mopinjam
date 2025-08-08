from django.utils.decorators import method_decorator
from django.views import View
from django.http import JsonResponse
from django.shortcuts import render, redirect
from services.utils import role_required
from apps.models import Product
from django.utils import timezone
from datetime import timedelta



@method_decorator(role_required(['root', 'admin', 'staff']), name='dispatch')
class ContentManagement(View):
    context = ''

    def get(self, request, *args, **kwargs):

        pass