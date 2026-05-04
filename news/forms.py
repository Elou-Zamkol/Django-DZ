from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Submit, Layout, Field
from .models import Article, Category


class ArticleForm(forms.ModelForm):
    new_category = forms.CharField(
        max_length=100, 
        required=False,
        label='Или создайте новую категорию',
        help_text='Оставьте пустым, если выбрали существующую'
    )

    class Meta:
        model = Article
        fields = ['title', 'category', 'image', 'preview_text', 'content']
        labels = {
            'title': 'Заголовок',
            'category': 'Категория',
            'image': 'Изображение',
            'preview_text': 'Текст превью',
            'content': 'Содержание',
        }
        help_texts = {
            'preview_text': 'Краткое описание для главной страницы. Если не указано, будет использовано начало статьи.',
            'image': 'Рекомендуемый размер: 1200x630px',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.form_enctype = 'multipart/form-data'
        self.helper.layout = Layout(
            Field('title', css_class='form-control'),
            Field('category', css_class='form-select'),
            Field('new_category', css_class='form-control'),
            Field('image', css_class='form-control'),
            Field('preview_text', css_class='form-control', rows=3),
            Field('content', css_class='form-control', rows=10),
            Submit('submit', 'Сохранить статью', css_class='btn btn-primary btn-lg w-100'),
        )
        self.fields['category'].required = False
        self.fields['category'].queryset = Category.objects.all()
        self.fields['category'].empty_label = 'Выберите категорию...'

    def clean(self):
        cleaned_data = super().clean()
        category = cleaned_data.get('category')
        new_category = cleaned_data.get('new_category')

        if not category and not new_category:
            raise forms.ValidationError('Выберите существующую категорию или создайте новую.')

        if new_category:
            category, created = Category.objects.get_or_create(
                name=new_category.strip(),
                defaults={'slug': self.slugify(new_category)}
            )
            cleaned_data['category'] = category

        return cleaned_data

    @staticmethod
    def slugify(text):
        import re
        text = text.lower().strip()
        text = re.sub(r'[^\w\s-]', '', text)
        text = re.sub(r'[-\s]+', '-', text)
        return text

    def save(self, commit=True):
        instance = super().save(commit=False)
        instance.category = self.cleaned_data.get('category')
        if commit:
            instance.save()
        return instance
