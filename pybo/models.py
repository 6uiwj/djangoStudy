from django.db import models

# Create your models here.

#속성이 변경되었을 때만 migrage 필요 
class Question(models.Model):
    subject = models.CharField(max_length=200)
    content = models.TextField()
    create_date = models.DateTimeField()

    def __str__(self):
        return self.subject

class Answer(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE) #외래키 delete cascade 옵션 
    content = models.TextField()
    create_date = models.DateTimeField()

    def __str__(self):
        return self.content