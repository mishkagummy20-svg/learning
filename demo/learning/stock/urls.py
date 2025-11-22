from django.urls import path
from . import views
from stock.views import stock_list, stock_detail, stock_buy, account

app_name = 'stock'

urlpatterns = [
    path('list/', stock_list, name='list'),
    path('detail/<int:pk>/', stock_detail, name='detail'),
    path('buy/<int:pk>/', stock_buy, name='buy'),
    path('account/', account, name='account'),
    path('<int:pk>/sell/', views.stock_sell, name='sell'),
]
