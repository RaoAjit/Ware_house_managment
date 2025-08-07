from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, StockTransaction, StockDetail
from .forms import StockTransactionForm, StockDetailFormSet

def index(request):
    products = Product.objects.all()
    stock_data = {}
    for product in products:
        stock = StockDetail.objects.filter(product=product)
        stock_qty = sum(s.quantity if s.transaction.transaction_type == "IN" else -s.quantity for s in stock)
        stock_data[product] = stock_qty

    transactions = StockTransaction.objects.all().order_by('-timestamp')
    return render(request, 'inventory/index.html', {'stock_data': stock_data, 'transactions': transactions})

def add_transaction(request):
    if request.method == 'POST':
        form = StockTransactionForm(request.POST)
        formset = StockDetailFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            transaction = form.save()
            stock_details = formset.save(commit=False)
            for detail in stock_details:
                detail.transaction = transaction
                detail.save()
            return redirect('index')
    else:
        form = StockTransactionForm()
        formset = StockDetailFormSet()
    return render(request, 'inventory/partials/add_transaction.html', {'form': form, 'formset': formset})

def delete_transaction(request, pk):
    transaction = get_object_or_404(StockTransaction, pk=pk)
    if request.method == 'POST':
        transaction.delete()
    return redirect('index')
