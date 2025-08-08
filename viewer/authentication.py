from django.shortcuts import render, redirect
from django.conf import settings
from django.views import View
from django.contrib.auth import authenticate, login, get_user_model, logout
from apps.models import Users
from django.http import JsonResponse
from services.utils import is_valid_phone_number
import json
from django.urls import reverse



class Authentication(View):
    
    context = ''

    def get(self, request, *args, **kwargs):
        
        if (self.context == 'merchant-login'):
            if (request.user.is_authenticated and request.user.role == 'merchant'):
                return redirect('merchant-dashboard')
            resp = render(template_name='login.html', request=request)
            return resp
        if (self.context == 'merchant-register'):
            if (request.user.is_authenticated and request.user.role == 'merchant'):
                return redirect('merchant-dashboard')
            resp = render(template_name='register.html', request=request)
            return resp
        if (self.context == 'merchant-logout'):
            if request.user.role == 'merchant':
                logout(request)
                return redirect('merchant-login')
            if request.user.role == 'customer':
                logout(request)
                return redirect('landing')
            return redirect('landing')
        
    def post(self, request, *args, **kwargs):
            
        if (self.context == 'merchant-login'):
            try:
                data = json.loads(request.body)
                phone = data.get('phone')
                pin = data.get('pin')
                
                if not phone or not pin:
                    return JsonResponse({'message': 'Nomor telepon dan PIN wajib diisi'}, status=400)

                sts_num, num = is_valid_phone_number(phone)
                
                if sts_num:    
                    user = authenticate(request, username=num, password=pin)
                    if user is not None:
                        print(user.role)
                        if user.is_active and user.role == 'merchant':
                            url_redirect = '/merchant/dashboard/'
                            login(request, user)
                            return JsonResponse({'message': 'Login berhasil', 'redirect_url': url_redirect})
                        else:
                            return JsonResponse({'message': 'Akun tidak diberi akses!'}, status=403)
                    else:
                        return JsonResponse({'message': 'PIN salah atau nomor tidak terdaftar'}, status=401)
                else:
                    return JsonResponse({'message': 'Nomor telepon tidak valid'}, status=401)
                    
            except json.JSONDecodeError:
                return JsonResponse({'message': 'Format JSON tidak valid'}, status=400)
            
        if (self.context == 'merchant-register'):
            try:
                data = json.loads(request.body)
                
                # Mapping field internal ke label user-friendly
                required_fields = {
                    'phone': 'Nomor Telepon',
                    'username': 'Nama Pengguna',
                    'pin': 'PIN',
                    'pinConfirmation': 'Konfirmasi PIN',
                }

                # Cari field yang kosong
                missing_fields = [
                    label for field, label in required_fields.items() if not data.get(field)
                ]

                if missing_fields:
                    return JsonResponse({
                        'message': f"Field berikut wajib diisi: {', '.join(missing_fields)}"
                    }, status=400)
                
                phone = data.get('phone')
                username = data.get('username')
                pin = data.get('pin')
                pinConfirmation = data.get('pinConfirmation')
                
                # Validasi username minimal 6 karakter
                if len(username) < 6:
                    return JsonResponse({'message': 'Nama Pengguna minimal 6 karakter'}, status=400)

                # Validasi PIN dan Konfirmasi PIN cocok
                if pin != pinConfirmation:
                    return JsonResponse({'message': 'PIN dan Konfirmasi PIN tidak cocok'}, status=400)

                # Validasi PIN minimal 4 digit dan angka saja (opsional tapi umum)
                if not pin.isdigit() or len(pin) < 4:
                    return JsonResponse({'message': 'PIN harus berupa angka dan minimal 4 digit'}, status=400)

                sts_num, num = is_valid_phone_number(phone)
                if sts_num:    
                    if Users.objects.filter(number_phone=num).exists():
                        return JsonResponse({'message': 'Nomor telepon telah digunakan'}, status=400)
                    if Users.objects.filter(name=username).exists():
                        return JsonResponse({'message': 'Username telah digunakan'}, status=400)
                        
                    user_model = get_user_model()
                    new_merchant = user_model.objects.create_user(number_phone=num, name=username, pin=pin, password=pin)
                    new_merchant.role = 'merchant'
                    new_merchant.save()
                    url_redirect = '/merchant/dashboard/'
                    login(request, new_merchant)
                    return JsonResponse({'message': 'Daftar berhasil', 'redirect_url': url_redirect})
                    
                else:
                    return JsonResponse({'message': 'Nomor telepon tidak valid'}, status=401)
                    
            except json.JSONDecodeError as err:
                return JsonResponse({'message': 'Registrasi gagal hubungi customer care.'}, status=400)


