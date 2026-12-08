# Plano de análise de segurança — Estante

## SAST (código-fonte)

Ferramenta sugerida: Bandit (Python). O workflow `.github/workflows/tests.yml` executa a análise em cada push e pull request e armazena `bandit-report.txt` como artefato. Também é possível executar localmente:

```bash
bandit -r accounts library integrations api reports config -f txt -o docs/seguranca/bandit-report.txt
```

O relatório gerado deve ser revisado manualmente. Para cada achado, registrar identificador, arquivo/linha, severidade, justificativa, correção ou risco aceito e resultado da nova verificação. O repositório inicial não inclui um relatório de execução real, pois ele depende de executar a ferramenta no ambiente do grupo.

## DAST (aplicação em execução)

Ferramenta sugerida: OWASP ZAP Baseline. Executar somente contra a URL de homologação/produção pertencente ao grupo e com autorização dos integrantes. Exemplo:

```bash
docker run --rm -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t https://URL-DA-APLICACAO -r zap-report.html
```

Não executar contra serviços de terceiros. Salvar o relatório em `docs/seguranca/`, revisar falsos positivos e corrigir os achados relevantes. Reexecutar após as correções. A URL real e o relatório DAST precisam ser preenchidos pelo grupo após a publicação.

## Registro obrigatório por execução

- Ferramenta e versão:
- Data/hora:
- Branch e commit:
- URL/escopo autorizado (DAST):
- Configuração/parâmetros:
- Quantidade por severidade:
- Falsos positivos e justificativas:
- Correções realizadas:
- Riscos aceitos e responsável pela decisão:
- Resultado da verificação posterior:
