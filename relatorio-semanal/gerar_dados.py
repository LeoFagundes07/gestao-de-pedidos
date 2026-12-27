"""Cria exportações fictícias de checklists de uma empresa de impressão 3D."""
import random
from datetime import date
from pathlib import Path
from openpyxl import Workbook

PASTA = Path(__file__).parent / "dados"
EQUIPAMENTOS = [f"Impressora {n:02d}" for n in range(1, 9)] + ["Estufa de filamento", "Lixadeira"]
CHECKLISTS = ["Início de turno", "Limpeza da mesa", "Nivelamento", "Estoque de filamento"]
DIAS = [date(2026, 12, d) for d in (1, 2, 3, 4, 7, 8, 9, 10)]
CHANCE = {1: 0.80, 2: 0.88, 3: 0.97}


def registros(unidade, rotas, semente):
    sorteio = random.Random(semente)
    for dia in DIAS:
        for rota in rotas:
            for equipamento, checklist in sorteio.sample([(e, c) for e in EQUIPAMENTOS for c in CHECKLISTS], 8):
                s = sorteio.random()
                status = "Concluído" if s < CHANCE[rota] else "Em andamento" if s < CHANCE[rota] + 0.03 else "Não iniciado"
                yield [status, f"ROTA_{rota}_UNIDADE_{unidade}", equipamento, checklist, dia, "Diária"]


def salvar(nome, linhas):
    wb = Workbook(); ws = wb.active
    ws.append(["Status", "Usuário", "Unidade", "Checklist", "Data inicial", "Repetição"])
    for l in linhas: ws.append([x.strftime("%d/%m/%Y") if isinstance(x, date) else x for x in l])
    PASTA.mkdir(exist_ok=True); wb.save(PASTA / nome)


u1, u2 = list(registros(1, (1, 2, 3), 1)), list(registros(2, (1, 2), 2))
salvar("unidade1.xlsx", u1); salvar("unidade2.xlsx", u2)
# Semana anterior: só até 04/12, com três itens que depois foram concluídos
antes = [l[:] for l in u1 if l[4] <= date(2026, 12, 4)]
for l in [l for l in antes if l[0] == "Concluído"][:3]: l[0] = "Não iniciado"
salvar("unidade1_anterior.xlsx", antes)
