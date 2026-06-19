from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import render
from .models import Question

# Create your views here.
def index(request):
    question_list = Question.objects.order_by('-create_date') # '-': 역순 정렬
    context = {'question_list': question_list}
    return render(request, 'pybo/question_list.html', context) #render: 파이썬 데이터를 템플릿에 적용하여 HTML로 변환 
    # render = spring의 model?