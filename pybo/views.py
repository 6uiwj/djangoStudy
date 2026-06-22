from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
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

def answer_create(request, question_id): #매개변수인 request 객체를 통해 form text를 읽음 
    question = get_object_or_404(Question, pk = question_id)
    #request.Post.get('content') : POST 방식으로 전송된 폼 데이터 중 content항목의 값을 의미
    #question.answer_set : 해당 질문제 연결된 답변을 의미 (FK로 연결해놨기 때문에 접근 가능)
    question.answer_set.create(content=request.POST.get('content'), create_date = timezone.now())
    return redirect('pybo:detail', question_id=question.id)


"""
 [[Generic View]] <- Repetitive code patterning

    class IndexView(generic.ListView):
        def get_queryset(self):
            return Question.objects.order_by('-create_date')

    class DetailView(generic.DetailView):
        model = Question
"""    

"""
[[Save answer Method 2]
from .models import Answer
...
def answer_create(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    answer = Answer(question = question, content = request.POST.get('content'), create_date = timezone.now())
    answer.save()
    return redirect('pybo:detail', question_id = question_id)
"""