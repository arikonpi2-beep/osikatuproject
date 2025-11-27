from django.shortcuts import render
# django.views.generic.baseからTemplateViewをインポート
from django.views.generic.base import TemplateView
# Create your views here.
from django.views.generic import ListView, DetailView
# django.views.genericからFormViewをインポート
from django.views.generic import FormView
# django.urlsからreverse_lazyをインポート
from django.urls import reverse_lazy
# formsモジュールからContactFormをインポート
from .forms import ContactForm
# django.contribからmesseagesをインポート
from django.contrib import messages
# django.core.mailモジュールからEmailMessageをインポート
from django.core.mail import EmailMessage
# django.views.generic import CreateView
from django.views.generic import CreateView
# post_formsモジュールからPostFormをインポート
from .post_forms import PostForm
# method_decoratorをインポート
from django.utils.decorators import method_decorator
# login_requiredをインポート
from django.contrib.auth.decorators import login_required
from .models import Post
from django.views.generic import DeleteView, UpdateView


class IndexView(ListView):
    template_name = 'index.html'
    paginate_by = 6
    
    def get_queryset(self):
        if self.request.user.is_authenticated:
            return Post.objects.filter(
                user=self.request.user
            ).order_by("id")
            
        else:
            return Post.objects.none()

class ContactView(FormView):
    template_name = 'contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('osikatu:contact')
    
    def form_valid(self, form):
        name = form.cleaned_data['name']
        email = form.cleaned_data['email']
        title = form.cleaned_data['title']
        message = form.cleaned_data['message']
        subject = 'お問い合わせ: {}'.format(title)
        message = \
            '送信者名: {0}\nメールアドレス: {1}\n タイトル:{2}\n メッセージ:\n{3}'\
            .format(name, email, title, message)
        
        from_email = 'tck2563847@stu.o-hara.ac.jp'
        to_list = ['tck2563847@stu.o-hara.ac.jp']
        
        message = EmailMessage(subject=subject, body=message, from_email=from_email, to=to_list,)
        
        message.send()
        messages.success(self.request, 'お問い合わせは正常に送信されました。')
        return super().form_valid(form)

@method_decorator(login_required, name='dispatch')
class CreatePostView(CreateView):
    '''写真投稿ページのビュー
    PosFormで定義されているモデルとフィールドと連携して投稿データをデータベースに投稿する
    
    Attributes:
    form_class: モデルとフィールドが登録されたフォームクラス
    template_name: レンダリングするテンプレート
    success_url : データベースへの登録完了後のリダイレクト先
    '''
    # forms.pyのPostFormをフォームクラスとして登録
    form_class = PostForm
    # レンダリングするテンプレート
    template_name = 'post.html'
    # フォームデータ登録完了後のリダイレクト先
    success_url = reverse_lazy('osikatu:post_done')
    
    def form_valid(self, form):
        # commit=FalseにしてPOSTされたデータを取得
        postdata = form.save(commit=False)
        # 投稿ユーザーのidを取得してモデルのuserフィールドに格納
        postdata.user = self.request.user 
        # 投稿データをデータベースに登録
        postdata.save()
        # 戻り値はスーパークラスのform_valid()の戻り値(HttpResponseRedirect)
        return super().form_valid(form)

class PostSuccessView(TemplateView):
    template_name = 'post_success.html'

class CategoryView(ListView):
    template_name = 'index.html'
    paginate_by = 6
    
    def get_queryset(self):
        category_id = self.kwargs['category']
        categories = Post.objects.filter(
            category=category_id).order_by('-posted_at')
        return categories

class UserView(ListView):
    template_name ='index.html'
    paginate_by = 6
    
    def get_queryset(self):
        if self.request.user.is_authenticated:
            user_id = self.kwargs['user']
            user_list = Post.objects.filter(
                user=user_id).order_by('-posted_at')
            return user_list
            
        else:
            return Post.objects.none()

class DetailView(DetailView):
    template_name = 'detail.html'
    model = Post

class PostDeleteView(DeleteView):
    model = Post
    template_name = 'post_delete.html'
    success_url = reverse_lazy('osikatu:index')
    
    def delete(self, request, *args, **kwargs):
        
        return super().delete(request, *args, **kwargs)

class PostUpdateView(UpdateView):
    model= Post
    form_class = PostForm 
    template_name="post_edit.html"
    success_url=reverse_lazy("osikatu:index")

    def form_valid(self, form):
        postdata=form.save(commit=False)
        postdata.save()
        return super().form_valid(form)
# Create your views here.
