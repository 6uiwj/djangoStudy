from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.shortcuts import render
from .models import Question

# Create your views here.
def index(request):
    question_list = Question.objects.order_by('-create_date') # '-': 역순 정렬
    context = {'question_list': question_list}
    return render(request, 'pybo/question_list.html', context) #render: 파이썬 데이터를 템플릿에 적용하여 HTML로 변환 
    # render = spring의 model?

def detail(request, question_id):
    #question = Question.objects.get(id=question_id)
    question = get_object_or_404(Question, pk=question_id)
    context = {'question' : question}
    return render(request, 'pybo/question_detail.html', context)


"""
 Generic View <- Repetitive code patterning

    class IndexView(generic.ListView):
        def get_queryset(self):
            return Question.objects.order_by('-create_date')

    class DetailView(generic.DetailView):
        model = Question
"""    