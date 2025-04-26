from django.shortcuts import render, get_object_or_404
from .models import Quiz
from django.contrib.auth.decorators import login_required

def quiz_list(request):
    quizzes = Quiz.objects.all()
    return render(request, 'quiz/quiz_list.html', {'quizzes': quizzes})

@login_required
def take_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, pk=quiz_id)
    questions = quiz.questions.all()

    if request.method == 'POST':
        score = 0
        total = questions.count()
        for question in questions:
            selected = request.POST.get(str(question.id))
            if selected:
                choice = question.choices.get(id=int(selected))
                if choice.is_correct:
                    score += 1
        context = {
            'quiz': quiz,
            'score': score,
            'total': total,
            'submitted': True
        }
        return render(request, 'quiz/take_quiz.html', context)

    return render(request, 'quiz/take_quiz.html', {'quiz': quiz, 'questions': questions})

# Create your views here.
