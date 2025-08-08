from django.conf import settings
from django.views import View
from django.http import JsonResponse
from apps.models import Product
from django.utils import timezone
from datetime import timedelta
from services.utils import is_valid_name, is_valid_phone_number, generate_visit_id
from services.firebase import firebase_delete, firebase_upload
from django.contrib.auth import get_user_model
import datetime


class API(View):
    
    context = ''

    def get(self, request, *args, **kwargs):
        resp = JsonResponse({'status': False, 'data':{'msg': '403 Forbidden'}})     
        resp.status_code = 403
        return resp
        
    def post(self, request, *args, **kwargs):
        
        pass