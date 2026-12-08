from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from .openlibrary import search_books

@login_required
@require_GET
def search_api(request):
 q=request.GET.get('q','').strip()
 if not q: return JsonResponse({'detail':'Informe o parâmetro q.'},status=400)
 try: return JsonResponse({'results':search_books(q)})
 except Exception: return JsonResponse({'detail':'Serviço externo temporariamente indisponível.'},status=502)
