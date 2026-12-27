from datetime import date
from pathlib import Path
import pytest
import gerar_report as g

DADOS = Path(__file__).parent / "dados"


def item(status, equip="Impressora 01", dia=1, rota="ROTA_1_UNIDADE_1"):
    return dict(status=status, rota=rota, equip=equip, check="Limpeza", data=date(2026, 12, dia), rep="")


def test_contagem_e_percentual():
    v = g.contar([item("Concluído")] * 3 + [item("Não iniciado")])
    assert v == [4, 3, 0, 1] and g.pct(v[1] / v[0]) == "75,0%"


def test_comparativo_separa_novas_regularizadas_e_sumidas():
    antes = [item("Não iniciado", "A"), item("Não iniciado", "B"), item("Não iniciado", "C")]
    atual = [item("Não iniciado", "A"), item("Concluído", "B"), item("Em andamento", "D")]
    c = g.comparar(atual, antes)
    assert [r["equip"] for r in c["atuais"] if id(r) in c["novas"]] == ["D"]
    assert [r["equip"] for r in c["regular"]] == ["B"]
    assert [r["equip"] for r in c["sumiram"]] == ["C"]


def test_registro_repetido_conta_como_novo():
    c = g.comparar([item("Não iniciado"), item("Não iniciado")], [item("Não iniciado")])
    assert len(c["novas"]) == 1


def test_recusa_arquivo_de_outra_unidade(tmp_path):
    with pytest.raises(SystemExit, match="outra unidade"):
        g.main(["--unidade", "Unidade 2", "--atual", str(DADOS / "unidade1.xlsx"), "--saida", str(tmp_path)])


def test_gera_arquivos(tmp_path):
    g.main(["--unidade", "Unidade 1", "--atual", str(DADOS / "unidade1.xlsx"), "--anterior", str(DADOS / "unidade1_anterior.xlsx"), "--saida", str(tmp_path)])
    assert len(list(tmp_path.glob("*Comparativo.xlsx"))) == 1
    assert "Índice de conclusão" in (tmp_path / "email.txt").read_text(encoding="utf8")
