"""Gera o report de checklists (Excel + texto do e-mail) a partir das exportações.

Uso:
  python gerar_report.py --unidade "Unidade 1" --atual u1.xlsx [--anterior u1_antigo.xlsx]
                         --unidade "Unidade 2" --atual u2.xlsx [--anterior u2_antigo.xlsx]
                         --inicio 01/12/2026 --fim 11/12/2026 --saida pasta
Opções: --area "Produção"  --assinatura "Equipe de Produção"  --nomes renomeados.json
        --tipo preventivas (agrupa por checklist, em vez de rota)
"""
import argparse, json, re, unicodedata
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from openpyxl import Workbook, load_workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill

NAVY, BLUE, LIGHT, GRAY, WHITE = "183153", "275D91", "EAF2F8", "F7F9FB", "FFFFFF"
SLATE, RED, AMBER, GREEN = "475569", "C00000", "9C6500", "1E7B34"
F_RED, F_AMBER, F_GREEN = "FDE2E2", "FFF0CC", "E2F0D9"
STATUS = ("Concluído", "Em andamento", "Não iniciado")
MESES = "Janeiro Fevereiro Marco Abril Maio Junho Julho Agosto Setembro Outubro Novembro Dezembro".split()
COLUNAS = {"status": "status", "usuario": "rota", "unidade": "equip", "checklist": "check"}


def simples(t):
    t = unicodedata.normalize("NFD", str(t or "")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", t).strip()


def data(v):
    if isinstance(v, datetime): return v.date()
    if isinstance(v, date): return v
    return datetime.strptime(str(v).strip()[:10], "%d/%m/%Y").date()


def ler(caminho, nomes=None):
    """Lê a exportação. Colunas: Status, Usuário (rota), Unidade (equipamento), Checklist, data, repetição."""
    nomes = nomes or {}
    linhas = list(load_workbook(caminho, data_only=True).worksheets[0].iter_rows(values_only=True))
    pos = {}
    for i, nome in enumerate(linhas[0]):
        s = simples(nome)
        if s in COLUNAS: pos[COLUNAS[s]] = i
        elif s.startswith("data") and "data" not in pos: pos["data"] = i
        elif s.startswith("repet"): pos["rep"] = i
    faltam = {"status", "rota", "equip", "check", "data"} - set(pos)
    if faltam: raise SystemExit(f"{caminho}: não achei as colunas {sorted(faltam)}. Cabeçalho: {linhas[0]}")
    ok = {simples(s): s for s in STATUS}
    regs = []
    for n, l in enumerate(linhas[1:], 2):
        if not any(l): continue
        st = ok.get(simples(l[pos["status"]]))
        if not st: raise SystemExit(f"{caminho}, linha {n}: status desconhecido {l[pos['status']]!r}")
        eq = str(l[pos["equip"]] or "").strip()
        regs.append(dict(status=st, rota=str(l[pos["rota"]] or "").strip(), equip=nomes.get(eq, eq),
                         check=str(l[pos["check"]] or "").strip(), data=data(l[pos["data"]]),
                         rep=str(l[pos["rep"]] or "") if "rep" in pos else ""))
    return regs


def nome_rota(r):
    m = re.search(r"rota[_\s-]*(\d)", r, re.I)
    return f"Rota {m[1]} – {m[1]}º turno" if m else (r or "Sem rota")


def contar(regs):
    c = Counter(r["status"] for r in regs)
    return [len(regs)] + [c[s] for s in STATUS]


def pct(x): return f"{x * 100:.1f}".replace(".", ",") + "%" if round(x, 6) != 1 else "100%"
def mil(n): return f"{n:,}".replace(",", ".")
def dm(d): return d.strftime("%d/%m")
def chave(r): return (nome_rota(r["rota"]), r["equip"], r["check"], r["data"])
def ordem(r): return (r["data"], r["equip"], r["check"], nome_rota(r["rota"]))


def comparar(atual, anterior):
    """Compara pendências. Usa contagem para não perder registros repetidos."""
    pend = [r for r in atual if r["status"] != "Concluído"]
    antes = [r for r in anterior if r["status"] != "Concluído"]
    saldo = Counter(map(chave, antes)); novas = []
    for r in sorted(pend, key=ordem):
        if saldo[chave(r)] > 0: saldo[chave(r)] -= 1
        else: novas.append(id(r))
    feitos = Counter(chave(r) for r in atual if r["status"] == "Concluído")
    regular, sumiram = [], []
    for r in sorted(antes, key=ordem):
        k = chave(r)
        if saldo[k] > 0:
            saldo[k] -= 1
            if feitos[k] > 0: feitos[k] -= 1; regular.append(r)
            else: sumiram.append(r)
    return dict(antes=antes, atuais=pend, novas=set(novas), regular=regular, sumiram=sumiram)


def semanas(regs):
    g = defaultdict(list)
    for r in regs: g[r["data"] - timedelta(days=r["data"].weekday())].append(r)
    return [(f"{dm(min(r['data'] for r in v))} a {dm(max(r['data'] for r in v))}", contar(v)) for _, v in sorted(g.items())]


def pinta(ws, faixa, fundo=None, cor=None, negrito=False, tam=11, alt=None, h=None, italico=False, fmt=None):
    for lin in ws[faixa]:
        for c in lin:
            if fundo: c.fill = PatternFill("solid", fgColor=fundo)
            c.font = Font(name="Arial", size=tam, bold=negrito, italic=italico, color=cor or "1F2937")
            c.alignment = Alignment(horizontal=h, vertical="center", wrap_text=True)
            if fmt: c.number_format = fmt
        if alt: ws.row_dimensions[lin[0].row].height = alt


def cabecalho(ws, titulo, sub):
    ws.merge_cells("A1:F2"); ws["A1"] = titulo; pinta(ws, "A1:F2", NAVY, WHITE, True, 16, 23, "center")
    ws.merge_cells("A3:F3"); ws["A3"] = sub; pinta(ws, "A3:F3", LIGHT, NAVY, alt=27, h="center")
    ws.sheet_view.showGridLines = False


def tabela(ws, lin, cab, linhas, total, alt):
    """Tabela com percentual e total em fórmulas. Devolve a linha do total."""
    for j, t in enumerate(cab, 1): ws.cell(lin, j, t)
    pinta(ws, f"A{lin}:F{lin}", BLUE, WHITE, True, alt=28, h="center")
    a = lin + 1
    for i, (nome, v) in enumerate(linhas):
        r = a + i
        for j, x in enumerate([nome, *v], 1): ws.cell(r, j, x)
        ws.cell(r, 6, f"=IFERROR(C{r}/B{r},0)")
        pinta(ws, f"A{r}:F{r}", GRAY if i % 2 else None, alt=alt)
    t = a + len(linhas); ws.cell(t, 1, total)
    for c in "BCDE": ws[f"{c}{t}"] = f"=SUM({c}{a}:{c}{t - 1})"
    ws[f"F{t}"] = f"=IFERROR(C{t}/B{t},0)"
    pinta(ws, f"A{t}:F{t}", LIGHT, NAVY, True, alt=30)
    for r in range(a, t + 1):
        for c in "BCDEF": ws[f"{c}{r}"].alignment = Alignment(horizontal="center", vertical="center")
        ws[f"F{r}"].number_format = "0.0%"
    return t


def excel(u, regs, comp, ini, fim, area, tipo, destino):
    prev = tipo == "preventivas"
    grupo = (lambda r: r["check"]) if prev else (lambda r: nome_rota(r["rota"]))
    g = defaultdict(list)
    for r in regs: g[grupo(r)].append(r)
    linhas = [(k, contar(g[k])) for k in sorted(g)]
    ultimo = max(r["data"] for r in regs)
    wb = Workbook(); s = wb.active; s.title = f"Resumo {u}"; p = wb.create_sheet(f"Pendências {u}")
    nome = "PREVENTIVAS" if prev else "CHECKLISTS DE ROTA"
    cabecalho(s, f"{nome} | {area.upper()} – {u}", f"Período: {dm(ini)} a {fim:%d/%m/%Y}  |  {len(regs)} registros na exportação")
    t = tabela(s, 5, ["Tipo de preventiva" if prev else "Rota / Turno", "Total", "Concluídos", "Em andamento", "Não iniciados", "Conclusão"], linhas, f"TOTAL {u}", 27)
    n = t + 2
    s[f"A{n}"], s[f"D{n}"], s[f"E{n}"] = "PENDÊNCIAS NO PERÍODO", "Em andamento", f"=D{t}"
    s[f"A{n+1}"], s[f"B{n+1}"], s[f"D{n+1}"], s[f"E{n+1}"] = "Total", f"=D{t}+E{t}", "Não iniciados", f"=E{t}"
    pinta(s, f"A{n}:F{n+1}", GRAY, alt=22); s[f"A{n}"].font = Font(name="Arial", bold=True, color=NAVY)
    s[f"B{n+1}"].font = Font(name="Arial", bold=True, size=15, color=RED); n += 3
    sem = semanas(regs)
    if len(sem) > 1:
        n = tabela(s, n, ["Evolução por semana", "Programados", "Concluídos", "Em andamento", "Não iniciados", "Conclusão"], sem, "TOTAL", 25) + 2
    if comp:
        for j, x in enumerate(["Comparativo de pendências", "Anterior", "Atual", "Novas", "Regularizadas", "Diferença"], 1): s.cell(n, j, x)
        pinta(s, f"A{n}:F{n}", BLUE, WHITE, True, alt=28, h="center"); a = n + 1
        rotas = sorted({grupo(r) for r in comp["antes"] + regs})
        q = lambda l, k: sum(grupo(r) == k for r in l)
        for i, k in enumerate(rotas):
            r = a + i
            nov = sum(grupo(x) == k and id(x) in comp["novas"] for x in comp["atuais"])
            for j, x in enumerate([k, q(comp["antes"], k), q(comp["atuais"], k), nov, q(comp["regular"], k), f"=C{r}-B{r}"], 1): s.cell(r, j, x)
            pinta(s, f"A{r}:F{r}", GRAY if i % 2 else None, alt=25)
        r = a + len(rotas); s[f"A{r}"] = "TOTAL"
        for c in "BCDEF": s[f"{c}{r}"] = f"=SUM({c}{a}:{c}{r-1})"
        pinta(s, f"A{r}:F{r}", LIGHT, NAVY, True, alt=27)
        for x in range(a, r + 1):
            for c in "BCDEF": s[f"{c}{x}"].alignment = Alignment(horizontal="center", vertical="center")
            s[f"F{x}"].number_format = "+0;-0;0"
        n = r + 2
    notas = []
    if ultimo < fim: notas.append(f"Observação: os dados terminam em {dm(ultimo)}. Não há registros depois dessa data na exportação.")
    if comp and comp["sumiram"]: notas.append(f"{len(comp['sumiram'])} pendência(s) do relatório anterior não aparecem na exportação atual. Conferir se foram renomeadas ou retiradas da programação.")
    for x in notas:
        s.merge_cells(f"A{n}:F{n}"); s[f"A{n}"] = x; pinta(s, f"A{n}:F{n}", LIGHT, SLATE, italico=True, alt=32); n += 1
    for c, w in zip("ABCDEFG", (40 if prev else 31, 15, 16, 19, 18, 17, 3)): s.column_dimensions[c].width = w
    ch = BarChart(); ch.type, ch.grouping = "col", "clustered"; ch.title = "Execução por tipo" if prev else "Execução dos checklists por rota"
    ch.add_data(Reference(s, min_col=3, max_col=5, min_row=5, max_row=t - 1), titles_from_data=True)
    ch.set_categories(Reference(s, min_col=1, min_row=6, max_row=t - 1))
    for serie, cor in zip(ch.series, ("2F7D4F", "E0A100", RED)): serie.graphicalProperties.solidFill = cor
    ch.legend.position = "b"; ch.legend.overlay = False; ch.title.overlay = False; ch.roundedCorners = False
    ch.x_axis.delete = ch.y_axis.delete = False; ch.y_axis.number_format = "0"; ch.gapWidth = 60
    from openpyxl.chart.label import DataLabelList
    ch.dataLabels = DataLabelList(); ch.dataLabels.showVal = True
    for a_ in ("showSerName", "showCatName", "showLegendKey", "showPercent"): setattr(ch.dataLabels, a_, False)
    ch.width, ch.height = 22, 10; s.add_chart(ch, "H4"); s.freeze_panes = "A6"

    pend = sorted((r for r in regs if r["status"] != "Concluído"), key=ordem); c = contar(pend)
    cabecalho(p, f"PENDÊNCIAS DE {'PREVENTIVAS' if prev else 'CHECKLISTS'} – {u}",
              f"Período: {dm(ini)} a {fim:%d/%m/%Y}  |  {len(pend)} registros pendentes ({c[3]} não iniciados + {c[2]} em andamento)")
    if comp:
        p["A4"] = "Vermelho: nova pendência   |   Branco/cinza: já existia   |   Verde: regularizada"; p.merge_cells("A4:F4"); pinta(p, "A4:F4", None, SLATE, italico=True, tam=9)
    for j, x in enumerate(["Rota / Turno", "Equipamento / Unidade", "Checklist", "Data inicial", "Status", "Repetição"], 1): p.cell(5, j, x)
    pinta(p, "A5:F5", BLUE, WHITE, True, alt=30, h="center")

    def linha(i, r, fundo, cor):
        for j, x in enumerate([nome_rota(r["rota"]), r["equip"], r["check"], r["data"], r["status"], r["rep"]], 1): p.cell(i, j, x)
        pinta(p, f"A{i}:F{i}", fundo, alt=23, tam=10)
        p[f"D{i}"].number_format = "dd/mm/yyyy"; p[f"E{i}"].font = Font(name="Arial", size=10, bold=r["status"] == "Em andamento", color=cor)
        for k in "DEF": p[f"{k}{i}"].alignment = Alignment(horizontal="center", vertical="center")
    i = 6
    for r in pend:
        and_ = r["status"] == "Em andamento"; nova = comp and id(r) in comp["novas"]
        linha(i, r, F_RED if nova else F_AMBER if and_ else GRAY if i % 2 == 0 else None, AMBER if and_ else RED); i += 1
    if pend: p.auto_filter.ref = f"A5:F{i-1}"
    for tit, lst, fundo, cor, st in ((("REGULARIZADAS DESDE O RELATÓRIO ANTERIOR", comp["regular"], F_GREEN, GREEN, "Concluído"),
                                      ("NÃO APARECEM NA EXPORTAÇÃO ATUAL (CONFERIR)", comp["sumiram"], F_AMBER, AMBER, "A conferir")) if comp else ()):
        if lst:
            i += 1; p.merge_cells(f"A{i}:F{i}"); p[f"A{i}"] = f"{tit}: {len(lst)}"; pinta(p, f"A{i}:F{i}", LIGHT, NAVY, True, alt=26); i += 1
            for r in lst: linha(i, dict(r, status=st), fundo, cor); i += 1
    for c_, w in zip("ABCDEF", (24, 49, 52, 17, 19, 15)): p.column_dimensions[c_].width = w
    p.freeze_panes = "A6"
    for ws in (s, p):
        ws.page_setup.orientation, ws.page_setup.paperSize, ws.page_setup.fitToHeight = "landscape", 9, 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
    p.print_title_rows = "5:5"
    per = f"{ini:%d}a{fim:%d}_{MESES[fim.month-1]}_{fim.year}" if ini.month == fim.month else f"{ini:%d%m}a{fim:%d%m}_{fim.year}"
    arq = Path(destino) / f"Report_{'Preventivas' if prev else 'Checklists'}_{u.replace(' ', '')}_{per}{'_Comparativo' if comp else ''}.xlsx"
    wb.save(arq); return arq


def frase(v, conta=True):
    t, c, a, n = v
    partes = [f"{mil(c)} concluídos"] + ([f"{mil(a)} em andamento"] if a else []) + ([f"{mil(n)} não iniciados"] if n else [])
    return partes


def email(dados, ini, fim, area, assinatura):
    us = [u for u, _ in dados]; nomes = " e ".join(us) if len(us) < 3 else ", ".join(us[:-1]) + " e " + us[-1]
    L = [f"Assunto: Status dos Checklists de Rota – {area} | {dm(ini)} a {fim:%d/%m/%Y}", "", "Prezados,", "",
         f"Segue o status atualizado dos checklists de rota da {area}, referente ao período de {dm(ini)} a {fim:%d/%m/%Y}, " + (f"das unidades {nomes}." if len(us) > 1 else f"da unidade {nomes}.")]
    tot = [0] * 4
    for u, regs in dados:
        g = defaultdict(list)
        for r in regs: g[nome_rota(r["rota"])].append(r)
        L += ["", f"{u} – Resumo das execuções", ""]
        L += [f"• {k}: {mil(len(g[k]))} checklists | " + " | ".join(frase(contar(g[k]))) + "." for k in sorted(g)]
        v = contar(regs); tot = [a + b for a, b in zip(tot, v)]; f = frase(v)
        L += [f"• Total {u}: {mil(v[0])} checklists, sendo " + (", ".join(f[:-1]) + " e " + f[-1] if len(f) > 1 else f[0]) + ".", f"• Índice de conclusão: {pct(v[1] / v[0])}."]
    if len(dados) > 1:
        L += ["", f"Consolidado geral – {area}", "", f"• Total de checklists: {mil(tot[0])}", f"• Concluídos: {mil(tot[1])}", f"• Em andamento: {mil(tot[2])}", f"• Não iniciados: {mil(tot[3])}", f"• Índice geral de conclusão: {pct(tot[1] / tot[0])}."]
    return "\n".join(L + ["", "Seguem anexos os relatórios atualizados, com o detalhamento das pendências por rota, equipamento e data.", "", "O dashboard também está atualizado para acompanhamento das execuções e pendências.", "", "Atenciosamente,", "", assinatura, ""])


class Unidade(argparse.Action):
    def __call__(self, p, ns, v, opt=None):
        l = getattr(ns, "unidades", None) or []; ns.unidades = l
        if opt == "--unidade": l.append({"nome": v})
        elif not l: p.error("use --unidade antes de " + opt)
        else: l[-1][opt[2:]] = v


def main(argv=None):
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for o in ("--unidade", "--atual", "--anterior"): a.add_argument(o, action=Unidade)
    a.add_argument("--inicio"); a.add_argument("--fim"); a.add_argument("--nomes"); a.add_argument("--saida", default=".")
    a.add_argument("--area", default="Produção"); a.add_argument("--assinatura"); a.add_argument("--tipo", choices=["checklists", "preventivas"], default="checklists")
    o = a.parse_args(argv); Path(o.saida).mkdir(parents=True, exist_ok=True)
    nomes = json.loads(Path(o.nomes).read_text(encoding="utf8")) if o.nomes else {}
    un = getattr(o, "unidades", None) or a.error("informe --unidade e --atual")
    lidos = []
    for u in un:
        regs = ler(u["atual"], nomes); cod = simples(u["nome"]).replace(" ", "_")
        fora = Counter(r["rota"] for r in regs if re.search(r"unidade[_\s]?\d", simples(r["rota"])) and cod not in simples(r["rota"]).replace(" ", "_"))
        if fora: raise SystemExit(f"ATENÇÃO: {u['atual']} foi informado como {u['nome']}, mas tem rotas de outra unidade: {dict(fora)}")
        lidos.append((u, regs))
    todas = [r["data"] for _, g in lidos for r in g]
    ini = data(o.inicio) if o.inicio else min(todas); fim = data(o.fim) if o.fim else max(todas); dados = []
    for u, regs in lidos:
        fora = [r for r in regs if not ini <= r["data"] <= fim]
        if fora: print(f"{u['nome']}: {len(fora)} registro(s) fora do período foram deixados de fora")
        regs = [r for r in regs if ini <= r["data"] <= fim]
        comp = None
        if u.get("anterior"):
            ant = [r for r in ler(u["anterior"], nomes) if ini <= r["data"] <= fim]
            if not ant: print(f"{u['nome']}: o relatório anterior não tem datas deste período; sem comparativo")
            else: comp = comparar(regs, ant)
        arq = excel(u["nome"], regs, comp, ini, fim, o.area, o.tipo, o.saida); v = contar(regs)
        print(f"{u['nome']}: total {v[0]}, concluídos {v[1]}, em andamento {v[2]}, não iniciados {v[3]}, conclusão {pct(v[1]/v[0])} -> {arq.name}")
        rep = sum(x - 1 for x in Counter(map(chave, regs)).values() if x > 1)
        if rep: print(f"  {rep} registro(s) repetido(s) com mesma rota, equipamento, checklist e data: conferir")
        for k, q in Counter((nome_rota(r["rota"]), r["check"]) for r in regs if r["status"] != "Concluído").most_common(3): print(f"  pendências: {k[0]} | {k[1]}: {q}")
        if comp: print(f"  comparativo: antes {len(comp['antes'])}, agora {len(comp['atuais'])}, novas {len(comp['novas'])}, regularizadas {len(comp['regular'])}, a conferir {len(comp['sumiram'])}")
        dados.append((u["nome"], regs))
    if o.tipo == "checklists":
        txt = email(dados, ini, fim, o.area, o.assinatura or f"Equipe de {o.area}"); (Path(o.saida) / "email.txt").write_text(txt, encoding="utf8")


if __name__ == "__main__": main()
