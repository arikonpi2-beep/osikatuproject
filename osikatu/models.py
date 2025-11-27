from django.db import models

# accountsアプリのmodelsモジュールからCustomUserをインポート
from accounts.models import CustomUser

#在庫登録機能：登録日、購入した値段、購入した場所、メモ、カテゴリ、写真、保管場所

class Category(models.Model):
    '''投稿する写真のカテゴリを管理するモデル
    '''
    # カテゴリ名のフィールド
    title = models.CharField(
        verbose_name='カテゴリ', # フィールドのタイトル
        max_length=20)
    
    def __str__(self):
        '''オブジェクトを文字列に変換して返す
        
        Returns(str):カテゴリ名
        '''
        return self.title

class Post(models.Model):
    '''投稿されたデータを管理するモデル
    '''
    # CustomUserモデル(のuser_id)とPhotoPostモデルを
    # 1対多の関係で結び付ける
    # CustomUserが親でPhotoPostが子の関係となる
    user = models.ForeignKey(
        CustomUser,
        # フィールドのタイトル
        verbose_name='ユーザー',
        # ユーザーを削除する場合はそのユーザーの投稿データもすべて削除する
        on_delete=models.CASCADE
        )
    # Categoryモデル(のtitle)とPhotoPostモデルを
    # 1対多の関係で結び付ける
    # Categoryが親でPhotoPostが子の関係となる
    category = models.ForeignKey(
        Category,
        # フィールドのタイトル
        verbose_name='カテゴリ',
        # カテゴリに関連付けられた投稿データが存在する場合は
        # そのカテゴリを削除できないようにする
        on_delete=models.PROTECT
        )
    # タイトル用のフィールド
    title = models.CharField(
        verbose_name='タイトル', # フィールドのタイトル
        max_length=50        # 最大文字数は200
        )
    # コメント用のフィールド
    comment = models.TextField(
        verbose_name='メモ',  # フィールドのタイトル
        )
    # イメージのフィールド
    image = models.ImageField(
        verbose_name='写真',# フィールドのタイトル
        upload_to = 'photos',  # MEDIA_ROOT以下のphotosにファイルを保存
        blank=True,            # フィールド値の設定は必須でない
        null=True              # データベースにnullが保存されることを許容
        )
    
    # 投稿日時のフィールド
    posted_at = models.DateTimeField(
        verbose_name='投稿日時', # フィールドのタイトル
        auto_now_add=True       # 日時を自動追加
        )
    
    # 購入日のフィールド
    buy_date = models.CharField(
        verbose_name='お迎えした日(購入日)',  # フィールドのタイトル
        max_length=50,
        blank=True,            # フィールド値の設定は必須でない
        null=True              # データベースにnullが保存されることを許容
        )
    
    # 購入額のフィールド
    price = models.CharField(
        verbose_name='購入額',
        max_length=50,
        blank=True,            # フィールド値の設定は必須でない
        null=True              # データベースにnullが保存されることを許容
    )
    
    # 購入場所のフィールド
    meeting_place =models.TextField(
        verbose_name='出会った場所(購入場所)',
        max_length = 60,
        blank=True,            # フィールド値の設定は必須でない
        null=True              # データベースにnullが保存されることを許容
    )
    
    # 保管場所のフィールド
    storage = models.TextField(
        verbose_name='保管・飾っている場所',
        max_length=60
    )
    
    def __str__(self):
        '''オブジェクトを文字列に変換して返す
        
        Returns(str):投稿記事のタイトル
        '''
        return self.title
# Create your models here.
