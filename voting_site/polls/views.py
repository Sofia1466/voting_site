from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.urls import reverse

from .models import Poll, Choice
from .forms import PollForm, ChoiceForm


def poll_list(request):
    polls = Poll.objects.order_by('-created_at')
    return render(request, 'polls/poll_list.html', {'polls': polls})


def poll_detail(request, pk):
    poll = get_object_or_404(Poll, pk=pk, is_active=True)
    return render(request, 'polls/poll_detail.html', {'poll': poll})


def poll_results(request, pk):
    poll = get_object_or_404(Poll, pk=pk)
    return render(request, 'polls/poll_results.html', {'poll': poll})


def poll_vote(request, pk):
    poll = get_object_or_404(Poll, pk=pk, is_active=True)

    if request.method == 'POST':
        choice_id = request.POST.get('choice')
        if not choice_id:
            messages.error(request, "Оберіть варіант відповіді!")
            return redirect('poll_detail', pk=poll.pk)

        choice = get_object_or_404(Choice, pk=choice_id, poll=poll)
        choice.votes += 1
        choice.save()

        messages.success(request, "Дякуємо за ваш голос!")
        return redirect('poll_results', pk=poll.pk)

    return redirect('poll_detail', pk=poll.pk)


def poll_create(request):
    if request.method == 'POST':
        form = PollForm(request.POST)
        if form.is_valid():
            poll = form.save()
            messages.success(request, "Опитування створено! Додайте варіанти відповідей.")
            return redirect('choice_add', pk=poll.pk)
    else:
        form = PollForm()

    return render(request, 'polls/poll_create.html', {'form': form})


def choice_add(request, pk):
    poll = get_object_or_404(Poll, pk=pk)

    if request.method == 'POST':
        form = ChoiceForm(request.POST)
        if form.is_valid():
            choice = form.save(commit=False)
            choice.poll = poll
            choice.save()
            messages.success(request, "Варіант відповіді додано!")
            if 'add_another' in request.POST:
                return redirect('choice_add', pk=poll.pk)
            return redirect('poll_detail', pk=poll.pk)
    else:
        form = ChoiceForm()

    return render(request, 'polls/choice_add.html', {
        'poll': poll,
        'form': form,
    })
