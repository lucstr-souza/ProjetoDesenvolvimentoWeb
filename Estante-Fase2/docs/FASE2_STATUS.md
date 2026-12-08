# Fase 2 — situação da implementação

Este pacote implementa a base funcional do Estante com Django, autenticação, biblioteca pessoal, registro de sessões, meta anual, relatórios CSV/impressão, integração Open Library, API REST versionada e testes iniciais.

## Itens que dependem de ação do grupo

1. Criar `.env` a partir de `.env.example` e definir uma `SECRET_KEY` forte.
2. Executar migrations e criar superusuário.
3. Rodar testes e corrigir eventuais diferenças de ambiente.
4. Executar SAST e guardar o relatório real.
5. Publicar em serviço de hospedagem escolhido, configurar PostgreSQL, domínio e HTTPS.
6. Executar DAST autorizado contra a URL publicada e guardar o relatório real.
7. Atualizar README com URLs finais, integrantes/contas de teste e commit/tag de entrega.
8. Conferir a implementação dos recursos de API e demonstrá-los na apresentação.

**Importante:** não foram inventados URL pública, resultados de análise de segurança ou contas de produção. Esses itens só podem ser preenchidos após execução e publicação reais.
