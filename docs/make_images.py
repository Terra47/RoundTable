"""Generates the README images (SVG) in three languages, 900 px wide.
The chart numbers come from benchmark/results.csv. Every text line has a width limit (textLength).

Usage: python docs/make_images.py [output folder] [font family]"""
import csv
import math
import sys
from pathlib import Path
from xml.sax.saxutils import escape

REPO = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else REPO / "docs" / "images"
FONT = sys.argv[2] if len(sys.argv) > 2 else "Inter, 'Segoe UI', system-ui, -apple-system, Arial, sans-serif"
OUT.mkdir(parents=True, exist_ok=True)

PETROL, SAND, PAPER, EDGE, INK, MUTED = "#0F4C5C", "#D9B26F", "#F7F5F0", "#D8D2C4", "#1B2A2F", "#3A4A50"


def t(x, y, text, size=16, fill=INK, weight=400, anchor="start", maxw=None):
    """Texto com trava: se a estimativa passar de maxw, o navegador comprime ate caber."""
    extra = ""
    if maxw and len(text) * size * 0.56 > maxw:
        extra = f' textLength="{maxw}" lengthAdjust="spacingAndGlyphs"'
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{extra}>{escape(text)}</text>')


def svg(w, h, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}">\n{body}\n</svg>\n')


def panel(w, h):
    return f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="20" fill="{PAPER}" stroke="{EDGE}" stroke-width="2"/>'


L = {
    "en": dict(
        tagline="Work with your AI in an orderly way",
        sub="Read once. Ask first. Verify cheaply. Say what is pending.",
        flow_title="How a session runs",
        steps=[("Read once", ["CORE.md is read", "once per session"]),
               ("Ask first", ["Questions in one block,", "a suggestion for each"]),
               ("Plan", ["Short steps,", "in order"]),
               ("One step", ["Only what was asked,", "nothing extra"]),
               ("Verify", ["The cheapest check", "that proves it"]),
               ("Report", ["Done, Pending,", "Needs you"])],
        flow_footer=["Between sessions: a short handoff summary,", "and memory saved only after your yes."],
        council_title="The council: four voices, one answer",
        voices=[("Critic", ["Names a concrete way", "the idea fails"]),
                ("Creative", ["Proposes an alternative", "you did not mention"]),
                ("Optimist", ["Shows what the idea", "makes possible"]),
                ("Pragmatist", ["Weighs the cost and", "the simplest path"])],
        answer=("One answer", ["Recommendation,", "the argument that weighed most,", "what you decide"]),
        council_foot="Used for decisions, planning and new design. Skipped on small tasks.",
        chart_title="Estimated cost of one small task, in US$",
        legend="Each dot is one run. The bar is the mean.",
        bars=[["Without RoundTable"], ["First core"], ["Core with the", "cheap check"]],
        runs="runs", to="to", sep=".",
        chart_foot=["Claude Code, Sonnet 5.5, a contact page on a two-page site.", "Few runs: read it as a hint."],
        banner_alt="RoundTable. Work with your AI in an orderly way.",
    ),
    "pt-br": dict(
        tagline="Trabalhe com a sua IA de forma ordenada",
        sub="Leia uma vez. Pergunte antes. Verifique barato. Diga o que falta.",
        flow_title="Como uma sessão acontece",
        steps=[("Leia uma vez", ["O CORE.md é lido", "uma vez por sessão"]),
               ("Pergunte antes", ["Perguntas em bloco,", "com sugestão em cada"]),
               ("Planeje", ["Etapas curtas,", "em ordem"]),
               ("Um passo", ["Só o que foi pedido,", "sem extras"]),
               ("Verifique", ["A checagem mais barata", "que prove o resultado"]),
               ("Relate", ["Feito, Pendente,", "Depende de você"])],
        flow_footer=["Entre sessões: um resumo de passagem curto", "e memória gravada só depois do seu sim."],
        council_title="O conselho: quatro vozes, uma resposta",
        voices=[("Crítico", ["Aponta um cenário concreto", "em que a ideia falha"]),
                ("Criativo", ["Propõe uma alternativa", "que você não citou"]),
                ("Otimista", ["Mostra o que a ideia", "torna possível"]),
                ("Pragmático", ["Pesa o custo e o", "caminho mais simples"])],
        answer=("Uma resposta", ["Recomendação,", "o argumento que mais pesou,", "o que você decide"]),
        council_foot="Usado em decisões, planejamento e design novo. Dispensado em tarefas pequenas.",
        chart_title="Custo estimado de uma tarefa pequena, em US$",
        legend="Cada ponto é uma rodada. A barra é a média.",
        bars=[["Sem o RoundTable"], ["Primeiro núcleo"], ["Núcleo com a", "checagem barata"]],
        runs="rodadas", to="a", sep=",",
        chart_foot=["Claude Code, Sonnet 5.5, uma página de contato em um site de duas páginas.", "Poucas rodadas: leia como um indício."],
        banner_alt="RoundTable. Trabalhe com a sua IA de forma ordenada.",
    ),
    "es": dict(
        tagline="Trabaja con tu IA de forma ordenada",
        sub="Lee una vez. Pregunta antes. Verifica barato. Di lo que falta.",
        flow_title="Cómo transcurre una sesión",
        steps=[("Lee una vez", ["CORE.md se lee", "una vez por sesión"]),
               ("Pregunta antes", ["Preguntas en bloque,", "cada una con sugerencia"]),
               ("Planifica", ["Pasos cortos,", "en orden"]),
               ("Un paso", ["Solo lo pedido,", "sin extras"]),
               ("Verifica", ["La comprobación más", "barata que lo demuestre"]),
               ("Informa", ["Hecho, Pendiente,", "Depende de ti"])],
        flow_footer=["Entre sesiones: un resumen de traspaso corto", "y memoria guardada solo tras tu sí."],
        council_title="El consejo: cuatro voces, una respuesta",
        voices=[("Crítico", ["Señala un caso concreto", "en que la idea falla"]),
                ("Creativo", ["Propone una alternativa", "que no mencionaste"]),
                ("Optimista", ["Muestra lo que la idea", "hace posible"]),
                ("Pragmático", ["Sopesa el costo y el", "camino más simple"])],
        answer=("Una respuesta", ["Recomendación,", "el argumento que más pesó,", "lo que tú decides"]),
        council_foot="Se usa en decisiones, planificación y diseño nuevo. Se omite en tareas pequeñas.",
        chart_title="Costo estimado de una tarea pequeña, en US$",
        legend="Cada punto es una ejecución. La barra es el promedio.",
        bars=[["Sin RoundTable"], ["Primer núcleo"], ["Núcleo con la", "comprobación barata"]],
        runs="ejecuciones", to="a", sep=",",
        chart_foot=["Claude Code, Sonnet 5.5, una página de contacto en un sitio de dos páginas.", "Pocas ejecuciones: léelo como un indicio."],
        banner_alt="RoundTable. Trabaja con tu IA de forma ordenada.",
    ),
}


def banner(s):
    cx, cy = 190, 150
    seats = "".join(
        f'<circle cx="{cx + 108 * math.cos(math.radians(a)):.1f}" cy="{cy + 108 * math.sin(math.radians(a)):.1f}" r="17" fill="{SAND}"/>'
        for a in (45, 135, 225, 315))
    body = (f'<rect width="1200" height="300" rx="20" fill="{PETROL}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="66" fill="none" stroke="{PAPER}" stroke-width="8"/>'
            f'<circle cx="{cx}" cy="{cy}" r="30" fill="{PAPER}"/>{seats}'
            + t(360, 150, "RoundTable", 80, PAPER, 700, maxw=700)
            + t(362, 200, s["tagline"], 30, SAND, 600, maxw=780)
            + t(362, 246, s["sub"], 20, "#CFE0E3", maxw=780))
    return svg(1200, 300, s["banner_alt"], body)


def flow(s):
    w, h = 900, 590
    p = [panel(w, h), t(450, 58, s["flow_title"], 28, PETROL, 700, "middle", 800)]
    bw, bh, gap, x0 = 260, 150, 30, 30
    ys = [100, 310]
    centers = []
    for i, (title, lines) in enumerate(s["steps"]):
        row, col = divmod(i, 3)
        x, y = x0 + col * (bw + gap), ys[row]
        centers.append((x + bw / 2, y))
        p.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="14" fill="#FFFFFF" stroke="{PETROL}" stroke-width="2"/>')
        p.append(f'<circle cx="{x+34}" cy="{y+38}" r="18" fill="{PETROL}"/>')
        p.append(t(x + 34, y + 44, str(i + 1), 18, PAPER, 700, "middle"))
        p.append(t(x + 62, y + 45, title, 21, PETROL, 700, maxw=bw - 78))
        for j, line in enumerate(lines):
            p.append(t(x + 20, y + 92 + j * 28, line, 17, MUTED, maxw=bw - 36))
        if col < 2:
            ax = x + bw + gap / 2
            p.append(f'<path d="M{ax-5} {y+bh/2-11} L{ax+6} {y+bh/2} L{ax-5} {y+bh/2+11}" fill="none" stroke="{SAND}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    # conector do fim da linha 1 para o inicio da linha 2
    (x3, y3), (x4, y4) = centers[2], centers[3]
    ymid = y3 + bh + 30
    p.append(f'<path d="M{x3} {y3+bh} V{ymid} H{x4} V{y4-6}" fill="none" stroke="{SAND}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(f'<path d="M{x4-9} {y4-16} L{x4} {y4-4} L{x4+9} {y4-16}" fill="none" stroke="{SAND}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(f'<rect x="30" y="486" width="840" height="82" rx="14" fill="{PETROL}"/>')
    for j, line in enumerate(s["flow_footer"]):
        p.append(t(450, 520 + j * 27, line, 19, PAPER, 500, "middle", 780))
    return svg(w, h, s["flow_title"], "\n".join(p))


def council(s):
    w, h = 900, 570
    p = [panel(w, h), t(450, 58, s["council_title"], 28, PETROL, 700, "middle", 820)]
    cx, cy = 450, 300
    boxes = [(450, 150, 280), (765, 300, 230), (450, 450, 280), (135, 300, 230)]  # cima, direita, baixo, esquerda
    # conectores (da borda da caixa ate a borda do centro)
    p.append(f'<line x1="450" y1="198" x2="450" y2="{cy-60}" stroke="{SAND}" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 12"/>')
    p.append(f'<line x1="450" y1="402" x2="450" y2="{cy+60}" stroke="{SAND}" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 12"/>')
    p.append(f'<line x1="250" y1="{cy}" x2="{cx-150}" y2="{cy}" stroke="{SAND}" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 12"/>')
    p.append(f'<line x1="650" y1="{cy}" x2="{cx+150}" y2="{cy}" stroke="{SAND}" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 12"/>')
    title, lines = s["answer"]
    p.append(f'<rect x="{cx-150}" y="{cy-60}" width="300" height="120" rx="26" fill="{PETROL}"/>')
    p.append(t(cx, cy - 22, title, 23, PAPER, 700, "middle", 260))
    for j, line in enumerate(lines):
        p.append(t(cx, cy + 6 + j * 21, line, 15, "#CFE0E3", 400, "middle", 262))
    for (bx, by, bw), (name, lines) in zip(boxes, s["voices"]):
        bh = 96
        p.append(f'<rect x="{bx-bw/2}" y="{by-bh/2}" width="{bw}" height="{bh}" rx="14" fill="#FFFFFF" stroke="{PETROL}" stroke-width="2"/>')
        p.append(t(bx, by - 14, name, 21, PETROL, 700, "middle", bw - 30))
        for j, line in enumerate(lines):
            p.append(t(bx, by + 10 + j * 21, line, 15.5, MUTED, 400, "middle", bw - 30))
    p.append(t(450, 548, s["council_foot"], 15, MUTED, 400, "middle", 840))
    return svg(w, h, s["council_title"], "\n".join(p))


CUR_SEP = "."


def num(v):
    return f"{math.floor(v * 100 + 0.5 + 1e-9) / 100:.2f}".replace(".", CUR_SEP)


def read_costs():
    rows = list(csv.DictReader(open(REPO / "benchmark" / "results.csv", encoding="utf-8")))
    g = {"A": [], "B": [], "B-new-core": []}
    for r in rows:
        g[r["condition"]].append(float(r["total_cost_usd"]))
    return [g["A"], g["B"], g["B-new-core"]]


def chart(s, data):
    global CUR_SEP
    CUR_SEP = s["sep"]
    w, h = 900, 520
    p = [panel(w, h), t(450, 54, s["chart_title"], 26, PETROL, 700, "middle", 820),
         t(450, 86, s["legend"], 15, MUTED, 400, "middle", 820)]
    base, scale = 366, 500
    p.append(f'<line x1="50" y1="{base}" x2="850" y2="{base}" stroke="{EDGE}" stroke-width="2"/>')
    for i, (vals, name, col) in enumerate(zip(data, s["bars"], ["#9AA7AB", "#4F8794", PETROL])):
        cx = 165 + i * 285
        mean = sum(vals) / len(vals)
        bh, top = mean * scale, max(mean, max(vals)) * scale
        p.append(f'<rect x="{cx-65}" y="{base-bh:.1f}" width="130" height="{bh:.1f}" rx="8" fill="{col}"/>')
        p.append(t(cx, base - top - 26, f"US$ {num(mean)}", 23, INK, 700, "middle", 150))
        for j, v in enumerate(sorted(vals)):
            px = cx + (j - (len(vals) - 1) / 2) * 34
            p.append(f'<circle cx="{px:.1f}" cy="{base - v * scale:.1f}" r="8" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/>')
        for j, line in enumerate(name):
            p.append(t(cx, base + 32 + j * 22, line, 18, INK, 700, "middle", 255))
        p.append(t(cx, base + 32 + len(name) * 22 + 8, f"{len(vals)} {s['runs']}: {num(min(vals))} {s['to']} {num(max(vals))}", 15, MUTED, 400, "middle", 255))
    for j, line in enumerate(s["chart_foot"]):
        p.append(t(450, 478 + j * 20, line, 14.5, MUTED, 400, "middle", 840))
    return svg(w, h, s["chart_title"], "\n".join(p))


data = read_costs()
for code, s in L.items():
    (OUT / f"banner.{code}.svg").write_text(banner(s), encoding="utf-8")
    (OUT / f"flow.{code}.svg").write_text(flow(s), encoding="utf-8")
    (OUT / f"council.{code}.svg").write_text(council(s), encoding="utf-8")
    (OUT / f"cost.{code}.svg").write_text(chart(s, data), encoding="utf-8")
print("medias:", [round(sum(v) / len(v), 3) for v in data], "| n:", [len(v) for v in data], "| arquivos:", len(list(OUT.glob("*.svg"))))
