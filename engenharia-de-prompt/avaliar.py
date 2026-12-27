"""Compara as respostas de um modelo com os casos de teste. Uso: python avaliar.py respostas.json"""
import json
import sys
from pathlib import Path

CASOS = Path(__file__).parent / "casos-de-teste.json"


def avaliar(resposta, esperado):
    """Devolve a lista de problemas. Lista vazia significa que passou."""
    try:
        obtido = json.loads(resposta)
    except json.JSONDecodeError:
        return ["a resposta não é um JSON válido"]
    if not isinstance(obtido, dict) or set(obtido) != set(esperado):
        return ["os campos são diferentes do combinado"]
    problemas = []
    for campo, valor in esperado.items():
        recebido = obtido[campo]
        if campo == "falta" and isinstance(recebido, list):
            iguais = sorted(map(str, recebido)) == sorted(valor)
        else:
            iguais = recebido == valor
        if not iguais:
            problemas.append(f"{campo}: esperado {valor!r}, recebido {recebido!r}")
    return problemas


def main(arquivo):
    casos = json.loads(CASOS.read_text(encoding="utf-8"))
    respostas = json.loads(Path(arquivo).read_text(encoding="utf-8"))
    if len(respostas) != len(casos):
        sys.exit(f"São {len(casos)} casos, mas o arquivo tem {len(respostas)} respostas.")
    acertos = 0
    for numero, (caso, resposta) in enumerate(zip(casos, respostas), 1):
        problemas = avaliar(resposta, caso["esperado"])
        acertos += not problemas
        print(f"Caso {numero}: {'passou' if not problemas else '; '.join(problemas)}")
    print(f"{acertos} de {len(casos)} casos passaram")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
