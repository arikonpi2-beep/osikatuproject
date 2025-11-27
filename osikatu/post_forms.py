from django import forms
from django.forms import ModelForm
from .models import Post

class PostForm(ModelForm):
    
    class Meta:
        model = Post
        fields = ['category', 'title', 'comment', 'image', 'buy_date', 'price', 'meeting_place', 'storage',]
        
        
        widgets = {
                    'title':forms.TextInput(attrs={
                        'class': 'form-control',
                        'placeholder': '例）初めてお迎えした推しグッズ 商品名など'
                    }),
                    'comment': forms.Textarea(attrs={
                        'class': 'form-control',
                        'placeholder': 'メモ',
                        'rows': 4
                    }),
                    'buy_date': forms.DateInput(attrs={
                        'class': 'form-control',
                        'placeholder': '例）2025-10-15',
                        'type': 'date'  # HTML5のdateピッカー
                    }),
                    'price': forms.NumberInput(attrs={
                        'class': 'form-control',
                        'placeholder': '例）2500'
                    }),
                    'meeting_place': forms.TextInput(attrs={
                        'class': 'form-control',
                        'placeholder': '例）池袋サンシャインシティ'
                    }),
                    'storage': forms.TextInput(attrs={
                        'class': 'form-control',
                        'placeholder': '例）本棚の上段'
                    })
        }
