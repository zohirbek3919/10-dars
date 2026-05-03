from django.urls import path
from .views import home, new_detail, new_by_categories, add_new, update_new, delete_new

urlpatterns = [
    path('', home, name='home'),
    path('new/add/', add_new, name='add_new'),
    path('new/<int:new_id>/', new_detail, name='new_detail'),
    path('new/<int:new_id>/update/', update_new, name='update_new'),
    path('new/<int:new_id>/delete/', delete_new, name='delete_new'),
    path('category/<int:category_id>/', new_by_categories, name='category_new'),
]