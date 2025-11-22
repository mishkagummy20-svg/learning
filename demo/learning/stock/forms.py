from django import forms


class BuySellForm(forms.Form):
    price = forms.DecimalField(widget=forms.NumberInput(attrs={'readonly': 'readonly'}))
    amount = forms.IntegerField()
class SellForm(forms.Form):
    amount = forms.IntegerField(min_value=1, label="Количество")
    price = forms.FloatField(min_value=0.01, label="Цена")
