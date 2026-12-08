import csv

from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Sum
from django.http import HttpResponse
from django.shortcuts import render
from django.utils import timezone

from library.models import LibraryItem, ReadingSession


def _selected_year(request):
    """Obtém o ano selecionado no filtro do relatório."""
    raw_year = request.GET.get('ano', '').strip()

    try:
        year = int(raw_year) if raw_year else timezone.localdate().year
    except (TypeError, ValueError):
        year = timezone.localdate().year

    if year < 2000 or year > 3000:
        year = timezone.localdate().year

    return year


@login_required
def report(request):
    year = _selected_year(request)
    current_year = timezone.localdate().year

    # Busca todos os livros pertencentes ao usuário.
    items = LibraryItem.objects.filter(usuario=request.user).select_related('livro')

    # Livros adicionados no ano selecionado.
    year_added = items.filter(data_adicao__year=year)

    # Livros concluídos no ano selecionado.
    year_items = items.filter(status_leitura='lido', data_conclusao__year=year)

    # Sessões de leitura realizadas no ano selecionado.
    year_sessions = ReadingSession.objects.filter(
        item_biblioteca__usuario=request.user,
        data_sessao__year=year,
    )

    # Soma das páginas lidas nas sessões daquele ano.
    pages_in_year = year_sessions.aggregate(total=Sum('paginas_lidas'))['total'] or 0

    # Indicadores filtrados pelo ano selecionado.
    stats = {
        'total': year_added.count(),
        'lidos': year_items.count(),
        'lendo': year_added.filter(status_leitura='lendo').count(),
        'abandonados': year_added.filter(status_leitura='abandonado').count(),
        'media': year_items.exclude(nota__isnull=True).aggregate(value=Avg('nota'))['value'],
        'paginas': pages_in_year,
        'sessoes': year_sessions.count(),
        'concluidos_ano': year_items.count(),
    }

    # Busca a meta correspondente ao ano selecionado.
    goal = request.user.metas_anuais.filter(ano=year).first()

    # Lista de anos com movimentação para facilitar navegação no template.
    anos_conclusao = items.exclude(data_conclusao__isnull=True).values_list('data_conclusao__year', flat=True)
    anos_adicao = items.values_list('data_adicao__year', flat=True)
    anos_sessoes = ReadingSession.objects.filter(item_biblioteca__usuario=request.user).values_list(
        'data_sessao__year', flat=True
    )
    anos_metas = request.user.metas_anuais.values_list('ano', flat=True)
    anos_disponiveis = sorted(
        set([current_year, year, *anos_conclusao, *anos_adicao, *anos_sessoes, *anos_metas]),
        reverse=True,
    )

    return render(
        request,
        'reports/report.html',
        {
            'stats': stats,
            'itens': year_items,
            'ano': year,
            'goal': goal,
            'anos_disponiveis': anos_disponiveis,
        },
    )


@login_required
def export_csv(request):
    year = _selected_year(request)

    # Exporta somente os livros concluídos no ano selecionado.
    items = LibraryItem.objects.filter(
        usuario=request.user,
        status_leitura='lido',
        data_conclusao__year=year,
    ).select_related('livro')

    response = HttpResponse(content_type='text/csv; charset=utf-8')
    response['Content-Disposition'] = f'attachment; filename="relatorio-estante-{year}.csv"'
    response.write('\ufeff')

    writer = csv.writer(response, delimiter=';')
    writer.writerow(['Ano do relatório', year])
    writer.writerow([
        'Título',
        'Autor',
        'Gênero',
        'Status',
        'Nota',
        'Páginas lidas',
        'Total de páginas',
        'Data de conclusão',
    ])

    for item in items:
        writer.writerow([
            item.livro.titulo,
            item.livro.autor,
            item.livro.genero,
            item.get_status_leitura_display(),
            item.nota or '',
            item.paginas_lidas,
            item.livro.num_paginas or '',
            item.data_conclusao.strftime('%d/%m/%Y') if item.data_conclusao else '',
        ])

    return response
