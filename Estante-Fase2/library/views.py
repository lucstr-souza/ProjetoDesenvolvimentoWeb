from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from integrations.openlibrary import search_books
from .forms import AnnualGoalForm, BookForm, LibraryItemForm, ReadingSessionForm
from .models import AnnualGoal, LibraryItem, ReadingSession


@login_required
def dashboard(request):
    items = LibraryItem.objects.filter(usuario=request.user).select_related('livro')
    year = timezone.localdate().year
    goal = AnnualGoal.objects.filter(usuario=request.user, ano=year).first()

    stats = {
        'total': items.count(),
        'lidos': items.filter(status_leitura='lido').count(),
        'lendo': items.filter(status_leitura='lendo').count(),
        'abandonados': items.filter(status_leitura='abandonado').count(),
        'paginas': items.aggregate(v=Sum('paginas_lidas'))['v'] or 0,
        'sessoes': ReadingSession.objects.filter(item_biblioteca__usuario=request.user).count(),
    }

    return render(
        request,
        'library/dashboard.html',
        {
            'stats': stats,
            'goal': goal,
            'recentes': items[:5],
            'em_leitura': items.filter(status_leitura='lendo')[:3],
        },
    )


@login_required
def library_list(request):
    items = LibraryItem.objects.filter(usuario=request.user).select_related('livro')
    q = request.GET.get('q', '').strip()
    status = request.GET.get('status', '')
    genero = request.GET.get('genero', '')
    nota = request.GET.get('nota', '')

    if q:
        items = items.filter(Q(livro__titulo__icontains=q) | Q(livro__autor__icontains=q))
    if status:
        items = items.filter(status_leitura=status)
    if genero:
        items = items.filter(livro__genero__icontains=genero)
    if nota:
        items = items.filter(nota=nota)

    return render(
        request,
        'library/list.html',
        {
            'itens': items,
            'q': q,
            'status': status,
            'genero': genero,
            'nota': nota,
            'statuses': LibraryItem.Status.choices,
        },
    )


@login_required
def book_create(request):
    initial_book = {
        k: request.GET.get(k, '')
        for k in ('titulo', 'autor', 'genero', 'ano_publicacao', 'num_paginas', 'capa_url', 'open_library_id')
        if request.GET.get(k)
    }
    book_form = BookForm(request.POST or None, initial=initial_book)
    item_form = LibraryItemForm(request.POST or None)

    if request.method == 'POST' and book_form.is_valid() and item_form.is_valid():
        book = book_form.save()
        item = item_form.save(commit=False)
        item.usuario = request.user
        item.livro = book

        if item.status_leitura == LibraryItem.Status.READ and not item.data_conclusao:
            item.data_conclusao = timezone.localdate()

        try:
            item.save()
        except Exception:
            book.delete()
            messages.error(request, 'Este livro já está na sua biblioteca.')
            return redirect('book_create')

        messages.success(request, 'Livro adicionado à sua biblioteca.')
        return redirect('library_list')

    return render(
        request,
        'library/book_form.html',
        {
            'book_form': book_form,
            'item_form': item_form,
            'titulo': 'Adicionar livro',
        },
    )


@login_required
def book_update(request, pk):
    item = get_object_or_404(LibraryItem, pk=pk, usuario=request.user)
    book_form = BookForm(request.POST or None, instance=item.livro)
    item_form = LibraryItemForm(request.POST or None, instance=item)

    if request.method == 'POST' and book_form.is_valid() and item_form.is_valid():
        book_form.save()
        updated_item = item_form.save(commit=False)

        if updated_item.status_leitura == LibraryItem.Status.READ and not updated_item.data_conclusao:
            updated_item.data_conclusao = timezone.localdate()
        elif updated_item.status_leitura != LibraryItem.Status.READ:
            updated_item.data_conclusao = None

        updated_item.save()
        messages.success(request, 'Livro atualizado.')
        return redirect('book_detail', pk=item.pk)

    return render(
        request,
        'library/book_form.html',
        {
            'book_form': book_form,
            'item_form': item_form,
            'titulo': 'Editar livro',
        },
    )


@login_required
def book_detail(request, pk):
    item = get_object_or_404(LibraryItem.objects.select_related('livro'), pk=pk, usuario=request.user)
    session_form = ReadingSessionForm(request.POST or None, initial={'data_sessao': timezone.localdate()})

    if request.method == 'POST' and session_form.is_valid():
        session = session_form.save(commit=False)
        session.item_biblioteca = item

        if item.livro.num_paginas and item.paginas_lidas + session.paginas_lidas > item.livro.num_paginas:
            session_form.add_error('paginas_lidas', 'A soma das páginas não pode ultrapassar o total do livro.')
        else:
            session.save()
            messages.success(request, 'Sessão registrada e progresso atualizado.')
            return redirect('book_detail', pk=item.pk)

    return render(
        request,
        'library/detail.html',
        {
            'item': item,
            'session_form': session_form,
            'sessoes': item.sessoes.all(),
        },
    )


@login_required
def book_delete(request, pk):
    item = get_object_or_404(LibraryItem, pk=pk, usuario=request.user)
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Livro removido da biblioteca.')
        return redirect('library_list')
    return render(request, 'library/confirm_delete.html', {'item': item})


@login_required
def openlibrary_search(request):
    query = request.GET.get('q', '').strip()
    results = []
    error = ''

    if query:
        try:
            results = search_books(query)
        except Exception:
            error = 'Não foi possível consultar a Open Library agora. Você pode cadastrar o livro manualmente.'

    return render(
        request,
        'library/openlibrary.html',
        {
            'q': query,
            'results': results,
            'error': error,
        },
    )


@login_required
def goal_manage(request):
    raw_year = request.POST.get('ano') or request.GET.get('ano')
    try:
        year = int(raw_year) if raw_year else timezone.localdate().year
    except (TypeError, ValueError):
        year = timezone.localdate().year

    goal = AnnualGoal.objects.filter(usuario=request.user, ano=year).first()
    form = AnnualGoalForm(request.POST or None, instance=goal, initial={'ano': year})

    if request.method == 'POST' and form.is_valid():
        obj = form.save(commit=False)
        obj.usuario = request.user
        obj.save()
        messages.success(request, f'Meta anual de {obj.ano} salva.')
        return redirect(f'{request.path}?ano={obj.ano}')

    metas = request.user.metas_anuais.all()
    return render(
        request,
        'library/goal.html',
        {
            'form': form,
            'goal': goal,
            'ano': year,
            'metas': metas,
        },
    )
