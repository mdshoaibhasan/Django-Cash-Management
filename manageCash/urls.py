from django.urls import path
from .views import *

urlpatterns = [

    # AUTH
    path('', registerPage, name='register'),
    path('login/', loginPage, name='login'),
    path('logout/', logoutPage, name='logout'),

    # DASHBOARD
    path('dashboard/', dashboardPage, name='dashboard'),

    # PROFILE
    path('profile/update/', profileUpdatePage, name='update'),

    # CASH
    path('cash/add/', addCashPage, name='cash'),
    path('cash/list/', cashListPage, name='cash-list'),
    path('cash/edit/<int:pk>/', editCashPage, name='cash-edit'),
    path('cash/delete/<int:pk>/', deleteCashPage, name='cash-delete'),

    # EXPENSE
    path('expense/add/', addExpensePage, name='expense'),
    # path('expense/list/', , name='expense-list'),
    path('expense/edit/<int:pk>/', expenseEditPage, name='expense-edit'),
    path('expense/delete/<int:pk>/', expenseDeletePage, name='expense-delete'),
]