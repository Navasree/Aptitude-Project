import random
from django.shortcuts import render
from .models import Question

def quiz_home(request):
    category = request.GET.get('category')
    
    if category:
        all_qs = list(Question.objects.filter(category=category))
        sample_size = min(len(all_qs), 5)
        selected_qs = random.sample(all_qs, sample_size)
        
        # Save IDs and force session to save
        request.session['quiz_q_ids'] = [q.id for q in selected_qs]
        request.session.modified = True 
        return render(request, 'quiz/index.html', {'questions': selected_qs, 'category': category})

    if request.method == "POST":
        q_ids = request.session.get('quiz_q_ids', [])
        
        # If session failed, we try to get IDs from the form directly
        if not q_ids:
            return render(request, 'quiz/result.html', {'score': 0, 'total': 0, 'error': 'Session Timeout'})

        questions = Question.objects.filter(id__in=q_ids)
        score = 0
        for q in questions:
            user_selection = request.POST.get(f"question_{q.id}")
            if user_selection == q.correct_answer:
                score += 1
        
        return render(request, 'quiz/result.html', {'score': score, 'total': questions.count()})

    return render(request, 'quiz/index.html', {'questions': None})