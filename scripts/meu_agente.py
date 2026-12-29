#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Agente COMECAR: lê uma agenda local e separa os eventos de alto impacto."""
import csv
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

RAIZ = Path(__file__).resolve().parents[1]
PADRAO = RAIZ / "dados" / "agenda-exemplo.csv"
SAIDA = RAIZ / "saidas"
DISCLAIMER = "Conteúdo educacional. Não é recomendação individual de investimento."
COLUNAS = ["data", "horario_brasilia", "moeda", "evento", "impacto"]


def ler(caminho: Path):
    if not caminho.exists():
        raise SystemExit(f"Arquivo não encontrado: {caminho}")
    with caminho.open(encoding="utf-8-sig", newline="") as f:
        leitor = csv.DictReader(f)
        faltando = [c for c in COLUNAS if c not in (leitor.fieldnames or [])]
        if faltando:
            raise SystemExit("Colunas ausentes: " + ", ".join(faltando))
        return list(leitor)


def valor(linha, chave):
    v = (linha.get(chave) or "").strip()
    return v if v else "não encontrado"


def montar(linhas, caminho: Path) -> str:
    agora = datetime.now(ZoneInfo("America/Sao_Paulo")).strftime("%d/%m/%Y %H:%M")
    altos = [l for l in linhas if valor(l, "impacto").lower() == "alto"]
    outros = [l for l in linhas if valor(l, "impacto").lower() != "alto"]
    out = []
    out.append("MEU PRIMEIRO AGENTE · /meu-agente")
    out.append(f"Arquivo lido: {caminho.name}")
    out.append(f"Gerado em {agora} (horário de Brasília)")
    out.append("")
    out.append(f"Eventos lidos: {len(linhas)}")
    out.append(f"Eventos de alto impacto: {len(altos)}")
    out.append("")
    out.append("ALTO IMPACTO")
    if not altos:
        out.append("• nenhum evento de alto impacto neste arquivo")
    for l in altos:
        out.append(f"• {valor(l,'data')} · {valor(l,'horario_brasilia')} (Brasília) · {valor(l,'moeda')} · {valor(l,'evento')}")
    out.append("")
    out.append("DEMAIS EVENTOS DO ARQUIVO")
    if not outros:
        out.append("• nenhum")
    for l in outros:
        out.append(f"• {valor(l,'data')} · {valor(l,'horario_brasilia')} (Brasília) · {valor(l,'moeda')} · {valor(l,'evento')} · impacto {valor(l,'impacto')}")
    out.append("")
    out.append("O QUE ESTE AGENTE FEZ")
    out.append("• Leu o arquivo que você salvou.")
    out.append("• Separou os eventos marcados como alto impacto.")
    out.append("• Salvou este relatório na pasta saidas.")
    out.append("")
    out.append("Prompt responde. Agente trabalha.")
    out.append(DISCLAIMER)
    return "\n".join(out) + "\n"


def main():
    caminho = Path(sys.argv[1]) if len(sys.argv) > 1 else PADRAO
    if not caminho.is_absolute():
        caminho = (Path.cwd() / caminho).resolve()
    linhas = ler(caminho)
    texto = montar(linhas, caminho)
    SAIDA.mkdir(exist_ok=True)
    destino = SAIDA / "meu-agente.md"
    destino.write_text(texto, encoding="utf-8")
    print(texto, end="")
    print(f"Salvo em: {destino}")


if __name__ == "__main__":
    main()
