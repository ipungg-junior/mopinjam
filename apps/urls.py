from django.urls import path 
from .views import landing, detail_product
from viewer.dashboard import Dashboard
from viewer.authentication import Authentication
from viewer.content_dashboard import ContentManagement
from services.api import API

urlpatterns = [
    path('', landing, name='landing'),
    path('detail/<str:uid>/', detail_product, name='detail-product'),
    path('merchant/dashboard/', Dashboard.as_view(context='merchant-dashboard'), name='merchant-dashboard'),
    path('dashboard/partner/', Dashboard.as_view(context='partner-dashboard'), name='partner-dashboard'),
    path('dashboard/content-management/', ContentManagement.as_view(context='content-management'), name='content-management'),
    path('dashboard/partner/create-new/', Dashboard.as_view(context='new-partner'), name='new-partner'),
    path('dashboard/partner/delete/', Dashboard.as_view(context='delete-partner'), name='delete-partner'),
    path('merchant/login/', Authentication.as_view(context='merchant-login'), name='merchant-login'),
    path('merchant/register/', Authentication.as_view(context='merchant-register'), name='merchant-register'),
    path('merchant/logout/', Authentication.as_view(context='merchant-logout'), name='merchant-logout'),

    # API Based
    path('api/client-inbox/', API.as_view(context='api-client-inbox'), name='api-client-inbox'),
    path('api/visitor/', API.as_view(context='api-visitor'), name='api-visitor'),
    path('api/visitor/request/', API.as_view(context='api-visitor-request'), name='api-visitor-request'),
    path('api/reporter/', API.as_view(context='api-reporter'), name='api-reporter'),
    path('api/news/delete/', API.as_view(context='api-news-delete'), name='api-news-delete'),
    path('api/social-link/', API.as_view(context='api-social-link'), name='api-social-link'),
    path('api/edit-user/', API.as_view(context='api-edit-user'), name='api-edit-user'),
    path('api/content-management/homepage-upper/', API.as_view(context='api-update-homepage-upper'), name='api-update-homepage-upper'),
    path('api/content-management/about/', API.as_view(context='api-update-about'), name='api-update-about'),
    path('api/content-management/add-testimonial/', API.as_view(context='api-add-testimonial'), name='api-add-testimonial'),
    path('api/content-management/delete-testimonial/', API.as_view(context='api-delete-testimonial'), name='api-delete-testimonial'),
    path('api/content-management/add-product/', API.as_view(context='api-add-product'), name='api-add-product'),
    path('api/content-management/delete-product/', API.as_view(context='api-delete-product'), name='api-delete-product'),
]
