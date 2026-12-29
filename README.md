# Presente COMECAR · do prompt ao primeiro agente · @ocarlosveiga

**Prompt responde. Agente trabalha.**

Lê um arquivo local de agenda econômica, separa os eventos de alto impacto em horário de Brasília e salva um relatório. Mostra a diferença entre repetir uma pergunta no chat e deixar regras salvas para um agente.

Comando no Claude Code: /meu-agente

## O que você precisa

- Computador Windows ou Mac.
- Python 3.9 ou mais novo. O script usa só a biblioteca padrão.
- Claude Code, se quiser conversar com o agente. O script também roda sozinho no terminal.

## Windows

1. Extraia o zip.
2. Abra o PowerShell dentro da pasta agente-comecar.
3. Rode:

    python scripts\meu_agente.py

4. Para conversar, digite claude e depois /meu-agente.

## Mac

1. Extraia o zip.
2. Abra o Terminal dentro da pasta agente-comecar.
3. Rode:

    python3 scripts/meu_agente.py

4. Para conversar, digite claude e depois /meu-agente.

O arquivo dados/agenda-exemplo.csv traz a ata do FOMC de 30/12/2026 às 16:00, do calendário público daquela semana, e uma linha marcada como EXEMPLO.

Para outra agenda, use um CSV com as colunas data, horario_brasilia, moeda, evento e impacto, e passe o caminho do arquivo.

O resultado aparece na tela e fica salvo na pasta saidas.

## Licença

MIT. Veja LICENSE.

Conteúdo educacional. Não é recomendação individual de investimento.

**Carlos Veiga · @ocarlosveiga · Prompt responde. Agente trabalha.**
