from django_filters import FilterSet
from board.models import Comment, Post


class UserCommentFilter(FilterSet):

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        self.filters['post'].queryset = Post.objects.filter(user=user)
        self.filters['post'].label = ''
        self.filters['post'].field.empty_label = 'Все объявления'

        self.form.fields['post'].widget.attrs.update({
            'class': 'form-select',
            'style': 'width: 300px;'
        })

    class Meta:
        model = Comment
        fields = ['post']