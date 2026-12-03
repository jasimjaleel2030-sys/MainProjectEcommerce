from django import forms
from cart.models import OrderModel
class OrderForm(forms.ModelForm):
    payment_choices = [('online', 'Online'), ('cod', 'COD')]
    payment_method = forms.ChoiceField(choices=payment_choices)
    class Meta:
        model=OrderModel
        fields=['address','phone','payment_method']