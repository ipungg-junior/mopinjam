from django.shortcuts import render
from django.conf import settings
from services import utils


def landing(request):
    
    resp = render(template_name='index.html', request=request)
    resp.headers['Cache-Control'] = "no-cache, no-store, must-revalidate"
    resp.headers['Pragma'] = "no-cache"
    resp.headers['Expires'] = "0"
    return resp

def detail_product(request, uid):
    print(uid)
    resp = render(template_name='detail_product.html', request=request)
    resp.headers['Cache-Control'] = "no-cache, no-store, must-revalidate"
    resp.headers['Pragma'] = "no-cache"
    resp.headers['Expires'] = "0"
    return resp
