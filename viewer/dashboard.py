from django.utils.decorators import method_decorator
from django.views import View
from django.http import JsonResponse
from django.shortcuts import render, redirect
from services.utils import role_required
from services.firebase import firebase_upload, firebase_delete
from services.addons import analyze_storage
from django.utils import timezone
from datetime import timedelta



@method_decorator(role_required(['merchant']), name='dispatch')
class Dashboard(View):
    context = ''

    def get(self, request, *args, **kwargs):
        if self.context == 'merchant-dashboard':
            resp = render(template_name='main_dashboard.html', request=request)
            resp.headers['Cache-Control'] = "no-cache, no-store, must-revalidate"
            resp.headers['Pragma'] = "no-cache"
            resp.headers['Expires'] = "0"
            return resp


    def post(self, request, *args, **kwargs):
        
        pass