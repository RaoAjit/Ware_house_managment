from django import forms
from .models import StockTransaction, StockDetail, Product
from django.forms import inlineformset_factory

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'sku', 'description']

class StockTransactionForm(forms.ModelForm):
    class Meta:
        model = StockTransaction
        fields = ['transaction_type', 'remarks']

class StockDetailForm(forms.ModelForm):
    class Meta:
        model = StockDetail
        fields = ['product', 'quantity']

StockDetailFormSet = inlineformset_factory(
    StockTransaction, StockDetail, form=StockDetailForm, extra=1
)
