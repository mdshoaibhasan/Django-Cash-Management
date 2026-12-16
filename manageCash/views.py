from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Sum

from .models import *
from .forms import *

def registerPage(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration Successful')
            return redirect('login')
        
    form = RegisterForm()

    context ={
        'form': form,
        'form_title': "Register Here",
        'btn': "Register"
    }
        
    
    return render (request, 'auth/base.html',context)

def loginPage(request):
    if request.method == "POST":
        form = LoginForm(request, request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            messages.success(request, 'Login Successful')
            return redirect('dashboard')
        
    form = LoginForm()

    context ={
        'form': form,
        'form_title': "Login Here",
        'btn': "Login"
    }
        
    
    return render (request, 'auth/base.html',context)

def logoutPage(request):
    logout(request)
    return redirect('login')





@login_required
def dashboardPage(request):

    add_cash = AddCashModel.objects.filter(user=request.user).order_by('-id')
    exp = ExpenseModel.objects.filter(user=request.user).order_by('-id')

    total_income = add_cash.aggregate(total=Sum('amount'))['total']
    total_expense = exp.aggregate(total=Sum('amount'))['total']

    total_income = total_income if total_income else 0
    total_expense = total_expense if total_expense else 0

    total_save = total_income - total_expense

    context = {
        'add_cash': add_cash,
        'exp': exp,
        'total_income': total_income,
        'total_expense': total_expense,
        'total_save': total_save,
    }

    return render(request, 'pages/dashboard.html', context)


@login_required()
def profileUpdatePage(request):
    try:
        user_id = ProfileModel.objects.get(user=request.user)
    except ProfileModel.DoesNotExist:
        user_id = ProfileModel.objects.create(user=request.user)

    if request.method == "POST":
        form = ProfileUpdateForm(request.POST, request.FILES, instance=user_id)
        if form.is_valid():
            form.save()
            return redirect('dashboard')

    form = ProfileUpdateForm(instance=user_id)
    context = {
        'profile_form': form
    }

    return render(request, 'profileUpdate.html', context)


# @login_required
# def addCashPage(request):

#     form = AddCashForm(request.POST or None)

#     if request.method == "POST":
#         if form.is_valid():
#             cash = form.save(commit=False)
#             cash.user = request.user
#             cash.save()
#             messages.success(request, "Cash Added Successfully")
#             return redirect('dashboard')

#     return render(request, 'addcash.html', {
#         'form': form,
#         'form_title': "Add Cash",
#         'btn': "Add"
#     })

@login_required
def addCashPage(request):

    form = AddCashForm(request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            cash = form.save(commit=False)
            cash.user = request.user
            cash.save()
            messages.success(request, "Cash Added Successfully")
            return redirect('dashboard')
        else:
            print(form.errors)  # DEBUG (check terminal)

    return render(request, 'addcash.html', {
        'form': form,
        'form_title': "Add Cash",
        'btn': "Add"
    })

@login_required()
def editCashPage(request, pk):
    catch_id = get_object_or_404(AddCashModel, id=pk, user=request.user)
    if request.method == 'POST':
        form = AddCashForm(request.POST,instance = catch_id)
        if form.is_valid():

            data = form.save(commit=False)
            data.user = request.user
            data.save()
            return redirect('cash-list')

    title = "Edit Cash Form"
    btn= 'Edit'
    form = AddCashForm(instance=catch_id)
    
    context ={
        'form':form,
        'form_title':title,
        'btn': btn
    }
    return render(request,'editcash.html',context)

@login_required
def cashListPage(request):

    data = AddCashModel.objects.filter(user=request.user).order_by('-id')

    return render(request, 'cashList.html', {
        'data': data
    })

@login_required()
def deleteCashPage(request, pk):
    get_object_or_404(AddCashModel, id=pk, user=request.user).delete()
    return redirect('dashboard')


@login_required
def addExpensePage(request):

    form = ExpenseForm(request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            exp = form.save(commit=False)
            exp.user = request.user
            exp.save()
            messages.success(request, "Expense Added")
            return redirect('dashboard')

    return render(request, 'addcash.html', {
        'form': form,
        'form_title': "Add Expense",
        'btn': "Add"
    })


@login_required
def expenseEditPage(request, pk):

    exp = get_object_or_404(ExpenseModel, id=pk, user=request.user)

    form = ExpenseForm(request.POST or None, instance=exp)

    if request.method == "POST":
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()
            messages.success(request, "Expense Updated")
            return redirect('dashboard')

    return render(request, 'editcash.html', {
        'form': form,
        'form_title': "Edit Expense",
        'btn': "Update"
    })

@login_required()
def expenseDeletePage(request, pk):
    get_object_or_404(ExpenseModel, id=pk, user=request.user).delete()
    return redirect('dashboard')

