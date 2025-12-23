from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Question, Vote
import datetime
from django.http import HttpResponse




def question_detail(request, pk):
    question = get_object_or_404(Question, pk=pk)
    user_vote = None
    results = {'for': 0, 'against': 0, 'total': 0, 'for_pct': 0, 'against_pct': 0}

    # Считаем результаты голосования
    votes = Vote.objects.filter(question=question)
    total = votes.count()
    if total > 0:
        for_votes = votes.filter(choice=True).count()
        against_votes = total - for_votes
        results.update({
            'for': for_votes,
            'against': against_votes,
            'total': total,
            'for_pct': round(for_votes / total * 100, 1),
            'against_pct': round(against_votes / total * 100, 1),
        })

    # Проверяем, голосовал ли текущий пользователь
    if request.user.is_authenticated:
        user_vote = votes.filter(user=request.user).first()

    return render(request, 'polls/question_detail.html', {
        'question': question,
        'user_vote': user_vote,
        'results': results,
    })

@login_required
def vote(request, pk):
    question = get_object_or_404(Question, pk=pk)
    if question.is_expired():
        return redirect('question_detail', pk=pk)

    if request.method == 'POST':
        choice = request.POST.get('choice') == 'true'
        # Создаём голос, если его нет (защита от дубликатов)
        Vote.objects.get_or_create(
            user=request.user,
            question=question,
            defaults={'choice': choice}
        )
        return redirect('question_detail', pk=pk)
    return redirect('question_detail', pk=pk)

@login_required
def create_question(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        desc_short = request.POST.get('desc_short', '').strip()
        desc_full = request.POST.get('desc_full', '').strip()
        image = request.FILES.get('image')

        # Валидация: все поля обязательны (кроме image)
        if not title or not desc_short or not desc_full:
            return render(request, 'polls/create_question.html', {
                'error': 'Все поля обязательны для заполнения.',
                'title': title,
                'desc_short': desc_short,
                'desc_full': desc_full,
            })

        # Создаём вопрос
        question = Question.objects.create(
            title=title,
            description_short=desc_short,
            description_full=desc_full,
            image=image,
            author=request.user,
            created_at=timezone.now()
        )
        return redirect('question_detail', pk=question.pk)

    return render(request, 'polls/create_question.html')




def home(request):
    active_questions = Question.objects.filter(
        created_at__gte=timezone.now() - timezone.timedelta(seconds=30)
    ).order_by('-created_at')
    return render(request, 'polls/home.html', {'questions': active_questions})