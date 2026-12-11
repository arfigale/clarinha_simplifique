#!/usr/bin/env python3
"""Diagnóstico de leiturabilidade para textos em português.

Uso:
    python leiturabilidade.py arquivo.txt
    python leiturabilidade.py -            (lê da entrada padrão)
    python leiturabilidade.py antes.txt depois.txt   (compara os dois)

Calcula o índice Flesch adaptado ao português (Manual de Linguagem Simples
da Câmara, 2024) e aponta candidatos a problemas: frases longas, verbos
substantivados, voz passiva, siglas e "considerando que".

Tudo aqui é estimativa. A contagem de sílabas é heurística e os apontamentos
são candidatos, não erros: quem decide é a leitura humana.
"""
import io
import re
import sys

VOGAIS = "aeiouáéíóúâêôãõàü"
LIMITE_FRASE = 25

# Abreviações comuns em textos jurídicos que não encerram frase.
ABREV = [
    "art", "arts", "inc", "al", "fl", "fls", "n", "nº", "no", "p", "pp", "v",
    "sr", "sra", "srs", "dr", "dra", "exmo", "exma", "ilmo", "ilma", "v.sa",
    "s.a", "ltda", "etc", "cf", "ex", "obs", "proc", "min", "rel", "des",
    "dj", "dje", "res", "lc", "dec", "port", "par", "c", "cc", "ap", "resp",
    "re", "adi", "rcl", "hc", "ms", "ag", "agr", "ed", "emb", "tj", "stj",
    "stf", "trf", "jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago",
    "set", "out", "nov", "dez",
]

SUFIXOS_SUBST = ("ção", "ções", "mento", "mentos", "ância", "ência")
VERBOS_SUPORTE = (
    r"(realiza\w*|efetu\w*|proced\w*|promov\w*|fa[zç]\w*|feit\w*|fiz\w*|"
    r"execut\w*|dar|dá|dão|deu|deram|dado|dada|dando|tom\w*|opera\w*|implement\w*|elabor\w*)"
)
PASSIVA = re.compile(
    r"\b(é|são|foi|foram|será|serão|seja|sejam|fosse|fossem|"
    r"ser|sido|sendo|está|estão|fica|ficam|restou|restaram)\s+"
    r"(\w+\s+)?(\w{3,}(ado|ada|ados|adas|ido|ida|idos|idas|to|ta|tos|tas|ue|ues|sso|ssa|ssos|ssas))\b",
    re.IGNORECASE,
)
SIGLA = re.compile(r"\b[A-ZÁÉÍÓÚÂÊÔÃÕÇ]{2,}(?:/[A-Z]{2})?\b")
CONSIDERANDO = re.compile(r"\bconsiderando(-se)?\s+que\b", re.IGNORECASE)


def silabas(palavra: str) -> int:
    p = palavra.lower()
    p = re.sub(r"[^a-záéíóúâêôãõàüç]", "", p)
    if not p:
        return 0
    # ditongos e dígrafos vocálicos frequentes contam como um núcleo
    p = re.sub(r"(qu|gu)(?=[eiéíê])", "q", p)
    p = re.sub(r"(ão|õe|ãe|ai|ei|oi|ui|au|eu|ou|iu|éi|ói|éu)", "A", p)
    grupos = re.findall(r"[" + VOGAIS + "A]+", p)
    return max(1, len(grupos))


def dividir_frases(texto: str):
    t = texto
    for a in ABREV:
        t = re.sub(r"\b(" + re.escape(a) + r")\.", r"\1§", t, flags=re.IGNORECASE)
    t = re.sub(r"(\d)\.(\d)", r"\1§\2", t)  # 1.000, 0000000-00.2026
    partes = re.split(r"(?<=[.!?;:])\s+|\n\s*\n|\n\s*[-•*]\s+", t)
    frases = []
    for p in partes:
        p = p.replace("§", ".").strip()
        if len(palavras(p)) >= 2:
            frases.append(p)
    return frases


def palavras(texto: str):
    return re.findall(r"[A-Za-zÁÉÍÓÚÂÊÔÃÕÇáéíóúâêôãõàüç]+(?:-[A-Za-zà-ü]+)*", texto)


def flesch_faixa(indice: float) -> str:
    if indice >= 90:
        return "muito fácil"
    if indice >= 80:
        return "fácil"
    if indice >= 70:
        return "razoavelmente fácil"
    if indice >= 60:
        return "padrão (linguagem simples)"
    if indice >= 50:
        return "razoavelmente difícil"
    if indice >= 40:
        return "difícil"
    return "muito difícil"


def analisar(texto: str) -> dict:
    frases = dividir_frases(texto)
    pals = palavras(texto)
    n_pal = len(pals) or 1
    n_fr = len(frases) or 1
    n_sil = sum(silabas(p) for p in pals)
    indice = 248.835 - 1.015 * (n_pal / n_fr) - 84.6 * (n_sil / n_pal)

    longas = [(len(palavras(f)), f) for f in frases if len(palavras(f)) > LIMITE_FRASE]

    subst = []
    for f in frases:
        for m in re.finditer(
            VERBOS_SUPORTE + r"\s+(?:a|o|as|os|à|ao|às|aos|uma|um)?\s*(\w+)",
            f,
            re.IGNORECASE,
        ):
            if m.group(2).lower().endswith(SUFIXOS_SUBST):
                subst.append(m.group(0))
    seq = re.findall(
        r"\b\w+(?:ção|mento)\s+d[aeo]s?\s+\w+(?:ção|mento)\b", texto, re.IGNORECASE
    )

    passivas = [m.group(0) for m in PASSIVA.finditer(texto)]
    siglas = sorted(set(SIGLA.findall(texto)) - {"CONSIDERANDO", "RESOLVE", "II", "III", "IV", "VI", "VII", "VIII", "IX", "XI", "XII"})
    consid = len(CONSIDERANDO.findall(texto))

    return {
        "frases": len(frases),
        "palavras": len(pals),
        "media": len(pals) / n_fr,
        "flesch": indice,
        "faixa": flesch_faixa(indice),
        "longas": longas,
        "subst": subst + seq,
        "passivas": passivas,
        "siglas": siglas,
        "considerando": consid,
    }


def relatorio(nome: str, r: dict) -> str:
    out = [f"== {nome} =="]
    out.append(f"Frases: {r['frases']} | Palavras: {r['palavras']} | Média por frase: {r['media']:.1f}")
    out.append(f"Índice Flesch (estimado): {r['flesch']:.0f} – {r['faixa']}")
    out.append(f"Frases acima de {LIMITE_FRASE} palavras: {len(r['longas'])}")
    for n, f in r["longas"][:10]:
        out.append(f"  [{n}] {f[:140]}{'…' if len(f) > 140 else ''}")
    if r["subst"]:
        out.append("Possíveis verbos substantivados:")
        for s in r["subst"][:15]:
            out.append(f"  - {s}")
    if r["passivas"]:
        out.append("Possível voz passiva:")
        for s in r["passivas"][:15]:
            out.append(f"  - {s}")
    if r["siglas"]:
        out.append("Siglas (confira se foram explicadas na 1ª menção): " + ", ".join(r["siglas"]))
    if r["considerando"]:
        out.append(f"'considerando que': {r['considerando']} ocorrência(s)")
    return "\n".join(out)


def ler(caminho: str) -> str:
    if caminho == "-":
        return io.TextIOWrapper(sys.stdin.buffer, encoding="utf-8").read()
    with open(caminho, encoding="utf-8") as f:
        return f.read()


def main(argv):
    if not argv:
        print(__doc__)
        return 1
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    resultados = []
    for c in argv[:2]:
        r = analisar(ler(c))
        resultados.append(r)
        print(relatorio("entrada" if c == "-" else c, r))
        print()
    if len(resultados) == 2:
        a, d = resultados
        print("== Comparação ==")
        print(f"Flesch: {a['flesch']:.0f} → {d['flesch']:.0f} ({d['flesch'] - a['flesch']:+.0f})")
        print(f"Média de palavras por frase: {a['media']:.1f} → {d['media']:.1f}")
        print(f"Frases longas: {len(a['longas'])} → {len(d['longas'])}")
    print("Obs.: estimativas. A fórmula não avalia a escolha das palavras; use como diagnóstico.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
