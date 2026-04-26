from django.db import models

class Question(models.Model):
    CATEGORY_CHOICES = [
        ('Logical', 'Logical Reasoning'),
        ('Quantitative', 'Quantitative Aptitude'),
    ]
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='Logical')
    question_text = models.CharField(max_length=500)
    option1 = models.CharField(max_length=200)
    option2 = models.CharField(max_length=200)
    option3 = models.CharField(max_length=200)
    option4 = models.CharField(max_length=200)
    correct_answer = models.CharField(max_length=200)

    def __str__(self):
        return f"[{self.category}] {self.question_text}"