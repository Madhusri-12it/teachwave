from django.db import models
from django.contrib.auth.models import User 
from django.db.models.signals import post_save
from django.dispatch import receiver

# Create your models here.
class Intelligent(models.Model):
      # Linking to User model
    id=models.AutoField(auto_created=True,primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    number = models.IntegerField(default=12345)
    password = models.CharField(max_length=100)
    actor=models.CharField(max_length=1000)
    qualification=models.CharField(max_length=1000)
    subject=models.CharField(max_length=1000)
    address=models.CharField(max_length=1000)
    experience=models.CharField(max_length=1000)

    def __str__(self):
        return self.name
    
    
class Course(models.Model):
    cid = models.CharField(max_length=10, unique=True)
    cname = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.CharField(max_length=50)  # e.g., "6 weeks", "3 months"
    startDate = models.DateField()
    endDate = models.DateField()

    def __str__(self):
        return f"{self.cname} ({self.cid})"
    
class Requests(models.Model):
    tutorID=models.CharField(max_length=1000)
    id=models.AutoField(auto_created=True,primary_key=True)
    tname=models.CharField(max_length=1000)
    tsubject=models.CharField(max_length=1000)
    taddress=models.CharField(max_length=1000)
    tmobile=models.CharField(max_length=1000)
    tid=models.CharField(max_length=1000)
    uid=models.CharField(max_length=1000)
    uname=models.CharField(max_length=1000)
    uemail=models.CharField(max_length=1000)
    umobile=models.CharField(max_length=1000)
    status=models.CharField(max_length=1000)

    

class Category(models.Model):
   category_name = models.CharField(max_length=100)
   def __str__(self):
       return self.category_name
   def get_answer(self):
       answer_objs = Answer.objects.filter(question = self)
       data = []
       for answer_obj in answer_objs:
           data.append({
               'answer': answer_obj.answer,
               'is_correct' : answer_obj.is_correct
            })
       return data
   

class Question1(models.Model):
    category = models.ForeignKey(Category, related_name='questions', on_delete=models.CASCADE)
    question = models.CharField(max_length=100, default='question')
    marks = models.IntegerField(default=5)
    def __str__(self):
       return self.question

class Answer(models.Model):
    question = models.ForeignKey(Question1, related_name='question_answer', on_delete=models.CASCADE)
    answer = models.CharField(max_length=100)
    is_correct = models.BooleanField(default=False)
    def __str__(self):
       return self.answer
    
class QuizResult(models.Model):
    student = models.ForeignKey(Intelligent, on_delete=models.CASCADE)  # Assuming each result belongs to a user
    quiz = models.ForeignKey(Category, on_delete=models.CASCADE)
    correct_answers = models.IntegerField()
    total_questions = models.IntegerField()
    date_taken = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.student.name}'s result for {self.quiz.category_name}"
    
class Payment(models.Model):
    PAYMENT_METHODS = [
        ('credit_card', 'Credit Card'),
        ('paypal', 'PayPal'),
        ('bank_transfer', 'Bank Transfer'),
    ]

    user = models.ForeignKey(Intelligent, on_delete=models.CASCADE)  # Reference to Intelligent model (user)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)  # Reference to the course
    payment_method = models.CharField(max_length=50, choices=PAYMENT_METHODS)
    card_number = models.CharField(max_length=20, blank=True, null=True)  # Optional: Card number (you could mask it for security)
    cvv = models.CharField(max_length=4, blank=True, null=True)  # Optional: CVV
    card_expiry = models.DateField(blank=True, null=True)  # Expiry date of the card
    status = models.CharField(max_length=20, default='pending')  # Payment status (e.g., pending, completed)
    payment_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.name} - {self.course.cname} - {self.status}"
    

    
