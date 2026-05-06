from __future__ import annotations

from html import escape
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    ListFlowable,
    ListItem,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


OUTPUT_PDF = Path("intermediate_macro_study_guide.pdf")
OUTPUT_MD = Path("intermediate_macro_study_guide.md")


GUIDE_SECTIONS = [
    {
        "title": "1. Measurement, prices, and the labor market",
        "bullets": [
            "GDP measures market value of final goods and services produced within a country in a period.",
            "Expenditure identity: Y = C + I + G + NX. In a closed economy, NX = 0.",
            "Real GDP adjusts for price changes; nominal GDP uses current prices.",
            "GDP deflator = 100 x nominal GDP / real GDP. Inflation is the percentage change in a price index.",
            "CPI measures the cost of a fixed consumer basket; the GDP deflator covers domestically produced final goods.",
            "Labor force = employed + unemployed. Unemployment rate = unemployed / labor force.",
            "Natural unemployment includes frictional and structural unemployment; cyclical unemployment moves with recessions.",
        ],
    },
    {
        "title": "2. Classical national income model",
        "bullets": [
            "Long-run output is pinned down by production: Y = F(K, L), with K and L usually fixed in the short run of the classical model.",
            "Factor prices equal marginal products under competitive markets: real wage = MPL and real rental price = MPK.",
            "National saving in a closed economy: S = Y - C - G. Equilibrium requires S = I.",
            "Consumption rises with disposable income: C = C(Y - T). Investment falls as the real interest rate rises: I = I(r).",
            "Fiscal expansion lowers national saving and raises the real interest rate, crowding out investment in the long run.",
            "Tax cuts can raise consumption and reduce public saving unless fully offset by private saving.",
        ],
    },
    {
        "title": "3. Money, inflation, and interest rates",
        "bullets": [
            "Quantity equation: M V = P Y. If velocity and real output are stable, money growth drives inflation.",
            "Money demand can be written as M/P = L(i, Y) or M/P = kY in simple quantity-theory form.",
            "Fisher equation: i = r + expected inflation. Long-run money growth raises nominal interest rates through expected inflation.",
            "Liquidity preference in the short run: with P fixed, lower M reduces real balances and raises the interest rate.",
            "Seigniorage is revenue from money creation; high money growth can create high inflation or hyperinflation.",
            "Inflation costs include shoe-leather costs, menu costs, tax distortions, relative-price confusion, and arbitrary redistribution.",
        ],
    },
    {
        "title": "4. Open-economy long-run identities",
        "bullets": [
            "Net exports: NX = X - IM = Y - (C + I + G).",
            "Because S = Y - C - G, the key identity is NX = S - I.",
            "Trade surplus: NX > 0, saving exceeds investment, and the country is a net lender to the rest of the world.",
            "Trade deficit: NX < 0, investment exceeds saving, and the country is a net borrower.",
            "Small open economy with perfect capital mobility: r = r*, where r* is the exogenous world interest rate.",
            "Nominal exchange rate e is foreign currency per domestic currency in the practice-final convention; e up means appreciation.",
            "Real exchange rate epsilon measures relative price of domestic goods to foreign goods; appreciation reduces NX.",
        ],
    },
    {
        "title": "5. Growth and productivity",
        "bullets": [
            "Solow model: capital accumulation depends on saving/investment, depreciation, labor-force growth, and technology.",
            "Basic law of motion: change in k = s f(k) - (delta + n + g)k for capital per effective worker.",
            "Steady state occurs when investment per effective worker equals break-even investment.",
            "Higher saving raises steady-state capital and output levels, but not long-run growth of output per worker unless technology changes.",
            "Golden Rule capital maximizes consumption per effective worker: MPK - delta = n + g.",
            "Long-run growth in living standards mainly comes from technological progress.",
        ],
    },
    {
        "title": "6. Unemployment and labor-market frictions",
        "bullets": [
            "Job search creates frictional unemployment because matching workers to jobs takes time.",
            "Structural unemployment can arise when the real wage is above equilibrium due to minimum wages, unions, or efficiency wages.",
            "Efficiency-wage theories say firms may pay above-market wages to improve worker quality, effort, health, or retention.",
            "Policy can reduce natural unemployment by improving job matching, training, and incentives, but tradeoffs often exist.",
        ],
    },
    {
        "title": "7. Keynesian Cross and fiscal multipliers",
        "bullets": [
            "Planned expenditure: PE = C(Y - T) + I + G in the simple closed-economy model.",
            "Equilibrium condition: Y = PE. Inventories adjust when actual output differs from planned expenditure.",
            "Government-purchases multiplier: Delta Y = Delta G / (1 - MPC).",
            "Tax multiplier: Delta Y = -MPC x Delta T / (1 - MPC).",
            "Balanced-budget multiplier in the simple model equals 1: equal increases in G and T raise Y by the same amount.",
            "The Keynesian Cross assumes planned investment is fixed; IS-LM allows investment to depend on the interest rate.",
        ],
    },
    {
        "title": "8. IS-LM model and aggregate demand",
        "bullets": [
            "IS curve: combinations of r and Y that equilibrate the goods market. It slopes downward because lower r raises investment and income.",
            "IS shifts right from higher G, lower T, higher autonomous consumption, higher expected profitability, or higher MPC.",
            "LM curve: combinations of r and Y that equilibrate the money market. It slopes upward because higher Y raises money demand and r.",
            "LM shifts right/down when M rises or P falls; LM shifts left/up when M falls or P rises.",
            "IS-LM intersection determines short-run r and Y for given G, T, M, and P.",
            "Fiscal expansion raises Y and r in the short run; higher r crowds out some investment, so IS-LM effects are smaller than Keynesian Cross effects.",
            "Monetary expansion lowers r and raises Y in the short run.",
            "A lower price level increases M/P, shifts LM right, raises Y, and traces movement along the AD curve rather than shifting AD.",
        ],
    },
    {
        "title": "9. AS-AD, stabilization, and Phillips curve",
        "bullets": [
            "AD summarizes IS-LM equilibrium combinations of P and Y; it slopes downward because lower P raises real balances.",
            "LRAS is vertical at natural output; SRAS is often horizontal or upward sloping depending on the short-run model.",
            "Demand shocks move output and prices in the short run, but prices adjust over time and output returns to natural output.",
            "If Y is below natural output, downward pressure on prices raises M/P, shifts LM right, and moves the economy toward long-run equilibrium.",
            "Phillips curve links inflation to expected inflation, unemployment gap, and supply shocks.",
            "Disinflation often requires temporarily higher unemployment unless expectations adjust quickly and credibly.",
        ],
    },
    {
        "title": "10. Mundell-Fleming model",
        "bullets": [
            "Mundell-Fleming is IS-LM for a small open economy with fixed P and perfect capital mobility, so r = r*.",
            "IS*: Y = C(Y - T) + I(r*) + G + NX(e). Higher e means appreciation and lower NX, so IS* slopes downward in (Y, e).",
            "LM*: M/P = L(r*, Y). It is vertical because r* fixes money demand except for Y.",
            "Floating rates: fiscal expansion raises e and crowds out NX, leaving Y unchanged; monetary expansion lowers e, raises NX, and raises Y.",
            "Floating rates: import restrictions raise e and reduce exports, so NX and Y are unchanged while trade volume falls.",
            "Fixed rates: the central bank adjusts M to defend e. Fiscal expansion raises Y; monetary expansion is reversed; import restrictions raise Y and NX.",
            "Risk premium: r = r* + theta. Higher theta raises r, lowers investment, tends to depreciate the currency, and can trigger crises.",
        ],
    },
    {
        "title": "11. Exchange-rate regimes and policy tradeoffs",
        "bullets": [
            "Floating exchange rates allow monetary policy to target domestic stabilization goals but create exchange-rate volatility.",
            "Fixed exchange rates reduce exchange-rate uncertainty and can discipline monetary policy, but require intervention and foreign reserves.",
            "Impossible trinity: a country cannot simultaneously have fixed exchange rates, free capital mobility, and independent monetary policy.",
            "Currency boards and dollarization are stronger commitments to fixed exchange-rate discipline, but they reduce domestic monetary flexibility.",
            "A fixed rate can collapse if markets doubt the peg and the central bank lacks reserves to defend it.",
        ],
    },
    {
        "title": "12. Policy debates, debt, and exam strategy",
        "bullets": [
            "Stabilization policy debate: active policy can offset shocks, but lags and uncertainty can make intervention destabilizing.",
            "Rules versus discretion: rules improve credibility; discretion allows flexibility during unusual shocks.",
            "Government debt can crowd out capital, shift tax burdens, and reduce fiscal flexibility, though deficits may be useful in recessions or emergencies.",
            "Ricardian equivalence says forward-looking consumers may save tax cuts if they expect future taxes, weakening fiscal stimulus.",
            "For exam questions, first identify the model, then what is fixed, what shifts, and which market must return to equilibrium.",
        ],
    },
]


FORMULAS = [
    ["Concept", "Formula / rule", "Use"],
    ["GDP identity", "Y = C + I + G + NX", "Open-economy expenditure accounting"],
    ["Closed-economy saving", "S = Y - C - G", "Loanable-funds equilibrium"],
    ["Trade balance", "NX = S - I", "Connect trade deficits to borrowing"],
    ["GDP deflator", "100 x nominal GDP / real GDP", "Measure economy-wide prices"],
    ["Quantity equation", "M V = P Y", "Money, prices, and inflation"],
    ["Fisher equation", "i = r + expected inflation", "Nominal vs real interest rates"],
    ["Gov. multiplier", "1 / (1 - MPC)", "Keynesian Cross G changes"],
    ["Tax multiplier", "-MPC / (1 - MPC)", "Keynesian Cross T changes"],
    ["Money market", "M/P = L(r, Y)", "LM curve"],
    ["IS equation", "Y = C(Y - T) + I(r) + G", "Closed-economy goods market"],
    ["Mundell-Fleming IS*", "Y = C(Y - T) + I(r*) + G + NX(e)", "Small open economy goods market"],
    ["Mundell-Fleming LM*", "M/P = L(r*, Y)", "Small open economy money market"],
    ["Risk premium", "r = r* + theta", "Interest-rate differentials"],
]


POLICY_TABLE = [
    ["Policy / shock", "Closed IS-LM short run", "Small open floating", "Small open fixed"],
    ["Increase G", "Y up, r up, I down", "Y same, e up, NX down", "Y up, M up to defend peg"],
    ["Decrease T", "Y up, r up", "Y same, e up, NX down", "Y up, M up to defend peg"],
    ["Increase M", "Y up, r down", "Y up, e down, NX up", "No lasting effect; M reversed"],
    ["Import restriction", "Usually not central", "Y same, e up, NX same", "Y up, NX up, M up"],
    ["Risk premium up", "Usually not central", "r up, I down, e down; Y ambiguous", "Pressure on peg/reserves"],
]


PROBLEM_RECIPES = [
    (
        "Keynesian Cross multiplier problem",
        [
            "Write PE = C(Y - T) + I + G.",
            "Set Y = PE and solve for Y, or use the multiplier.",
            "For G changes, multiply Delta G by 1/(1 - MPC).",
            "For T changes, multiply Delta T by -MPC/(1 - MPC).",
        ],
    ),
    (
        "Money demand / LM calculation",
        [
            "Compute real money supply M/P.",
            "Set M/P equal to money demand L(r, Y).",
            "Solve for r if Y is fixed, or solve for Y if r is fixed.",
            "A higher M or lower P shifts LM right/down.",
        ],
    ),
    (
        "IS-LM policy question",
        [
            "Identify whether IS or LM shifts.",
            "Use the graph: IS right raises Y and r; LM right raises Y and lowers r.",
            "Remember crowding out: fiscal expansion raises r and reduces investment.",
            "A change in P moves LM and traces the AD curve; it does not shift AD by itself.",
        ],
    ),
    (
        "Mundell-Fleming question",
        [
            "First ask: floating or fixed exchange rate?",
            "Floating: e adjusts, and LM* pins down Y unless LM* shifts.",
            "Fixed: central bank changes M to keep e at the peg.",
            "Use the policy table for G, M, tariffs, and risk-premium shocks.",
        ],
    ),
]


EXAM_TIPS = [
    "Do not memorize only answer patterns. Practice translating words into model shifts.",
    "For every graph question, label axes, initial equilibrium, shifted curve, and new equilibrium.",
    "Separate short run from long run: fixed P in IS-LM/Mundell-Fleming; flexible P in long-run adjustment.",
    "In Mankiw-style questions, 'other things equal' usually means the named shock shifts one curve while the other curve initially stays put.",
    "Watch exchange-rate definitions. In the practice final, e is foreign currency per domestic currency, so e up is appreciation.",
    "For open-economy accounting, trade deficit and net capital inflow are two sides of the same outcome.",
]


PRACTICE_QUESTIONS = [
    {
        "prompt": "In the Keynesian Cross, if MPC = 0.8, the government-purchases multiplier is:",
        "choices": ["0.8", "1.25", "4", "5"],
        "answer": "D",
    },
    {
        "prompt": "If MPC = 0.75, a $100 tax increase changes equilibrium income by:",
        "choices": ["-$75", "-$100", "-$300", "-$400"],
        "answer": "C",
    },
    {
        "prompt": "The IS curve shows combinations of r and Y that equilibrate the:",
        "choices": ["money market", "labor market", "goods market", "foreign exchange market only"],
        "answer": "C",
    },
    {
        "prompt": "A decrease in the nominal money supply with P fixed shifts LM:",
        "choices": ["right/down", "left/up", "right/up", "not at all"],
        "answer": "B",
    },
    {
        "prompt": "A fiscal expansion in a closed-economy IS-LM model generally:",
        "choices": ["raises Y and lowers r", "raises Y and raises r", "lowers Y and raises r", "leaves Y unchanged always"],
        "answer": "B",
    },
    {
        "prompt": "Why is the fiscal multiplier smaller in IS-LM than in the simple Keynesian Cross?",
        "choices": ["Prices are fully flexible in IS-LM", "Fiscal expansion raises r and crowds out investment", "Taxes cannot affect consumption", "Money demand is zero"],
        "answer": "B",
    },
    {
        "prompt": "A fall in P, holding M fixed, shifts LM right because:",
        "choices": ["real money balances rise", "real money balances fall", "investment becomes autonomous", "government spending rises"],
        "answer": "A",
    },
    {
        "prompt": "The AD curve slopes downward partly because a lower price level:",
        "choices": ["reduces M/P", "raises M/P and raises Y in IS-LM", "raises taxes", "lowers natural output"],
        "answer": "B",
    },
    {
        "prompt": "In an open economy, NX = S - I means a trade deficit implies:",
        "choices": ["S > I", "S = I", "S < I", "exports must be zero"],
        "answer": "C",
    },
    {
        "prompt": "In a small open economy with perfect capital mobility:",
        "choices": ["r is set by domestic saving only", "r = r*", "NX must be zero", "fiscal policy changes r*"],
        "answer": "B",
    },
    {
        "prompt": "Under floating exchange rates in Mundell-Fleming, expansionary fiscal policy causes:",
        "choices": ["Y up, e down", "Y unchanged, e up", "Y down, e up", "Y up, e unchanged"],
        "answer": "B",
    },
    {
        "prompt": "Under floating exchange rates in Mundell-Fleming, expansionary monetary policy causes:",
        "choices": ["Y up, e down, NX up", "Y unchanged, e up, NX down", "Y down, e down, NX up", "Y unchanged, e unchanged"],
        "answer": "A",
    },
    {
        "prompt": "Under fixed exchange rates, an attempted monetary expansion is ineffective because:",
        "choices": ["IS* becomes vertical", "the central bank must reverse it to defend the peg", "taxes automatically rise", "NX cannot change"],
        "answer": "B",
    },
    {
        "prompt": "A risk premium in a small open economy is commonly written:",
        "choices": ["r = r* + theta", "r = theta - r*", "NX = theta - I", "M/P = theta"],
        "answer": "A",
    },
    {
        "prompt": "The impossible trinity says a country cannot simultaneously have fixed exchange rates, free capital mobility, and:",
        "choices": ["government spending", "independent monetary policy", "taxes", "exports"],
        "answer": "B",
    },
    {
        "prompt": "According to the quantity theory with stable V and Y, faster money growth mainly causes faster:",
        "choices": ["real GDP growth", "inflation", "capital accumulation", "labor-force growth"],
        "answer": "B",
    },
    {
        "prompt": "The Fisher equation links nominal interest rates to real interest rates and:",
        "choices": ["expected inflation", "government purchases", "net exports", "depreciation only"],
        "answer": "A",
    },
    {
        "prompt": "In the Solow model, a higher saving rate raises the steady-state level of output per worker but not the long-run growth rate unless:",
        "choices": ["taxes are zero", "technology grows faster", "money growth stops", "NX is positive"],
        "answer": "B",
    },
    {
        "prompt": "If the economy is below natural output in the AD-AS model, long-run adjustment tends to involve:",
        "choices": ["falling P and rising M/P", "rising P and falling M/P", "permanently lower natural output", "no price adjustment"],
        "answer": "A",
    },
    {
        "prompt": "A credible anti-inflation policy can lower the sacrifice ratio if it:",
        "choices": ["raises expected inflation", "quickly lowers expected inflation", "raises unemployment forever", "fixes GDP accounting"],
        "answer": "B",
    },
]


SHORT_ANSWER = [
    {
        "prompt": "Derive NX = S - I.",
        "answer": "Start with Y = C + I + G + NX. Rearranging gives NX = Y - C - G - I. Since S = Y - C - G, NX = S - I.",
    },
    {
        "prompt": "Explain crowding out in closed-economy IS-LM.",
        "answer": "A fiscal expansion shifts IS right, raising income and money demand. With a fixed money supply, the interest rate rises, reducing investment. That fall in investment is crowding out.",
    },
    {
        "prompt": "Why does a lower price level move the economy along the AD curve?",
        "answer": "Lower P raises real money balances M/P, shifting LM right and increasing equilibrium Y. The AD curve records these P-Y combinations; the price change itself is a movement along AD.",
    },
    {
        "prompt": "Compare fiscal policy under floating and fixed exchange rates in Mundell-Fleming.",
        "answer": "Under floating rates, fiscal expansion appreciates the currency and crowds out NX, leaving Y unchanged. Under fixed rates, the central bank expands M to prevent appreciation, so Y rises.",
    },
    {
        "prompt": "State the impossible trinity.",
        "answer": "A country cannot simultaneously maintain a fixed exchange rate, allow free international capital mobility, and run an independent monetary policy.",
    },
]


def styles():
    base = getSampleStyleSheet()
    base["Title"].alignment = TA_CENTER
    base["Title"].fontSize = 20
    base["Title"].leading = 24
    base["Heading1"].fontSize = 15
    base["Heading1"].leading = 18
    base["Heading2"].fontSize = 11.5
    base["Heading2"].leading = 14
    base["Normal"].fontSize = 9
    base["Normal"].leading = 11.5
    base.add(
        ParagraphStyle(
            name="Subtitle",
            parent=base["Normal"],
            alignment=TA_CENTER,
            fontSize=10,
            leading=13,
            textColor=colors.HexColor("#555555"),
        )
    )
    base.add(
        ParagraphStyle(
            name="Small",
            parent=base["Normal"],
            fontSize=7.8,
            leading=9.5,
        )
    )
    base.add(
        ParagraphStyle(
            name="Question",
            parent=base["Normal"],
            fontSize=8.8,
            leading=11.2,
            spaceBefore=4,
            spaceAfter=1.5,
        )
    )
    base.add(
        ParagraphStyle(
            name="Choice",
            parent=base["Normal"],
            fontSize=8.2,
            leading=10.2,
            leftIndent=12,
        )
    )
    return base


def p(text: str, style: ParagraphStyle) -> Paragraph:
    return Paragraph(escape(text), style)


def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#666666"))
    canvas.drawRightString(7.5 * inch, 0.35 * inch, f"Page {doc.page}")
    canvas.restoreState()


def add_bullets(story, bullets, style):
    story.append(
        ListFlowable(
            [ListItem(p(bullet, style), leftIndent=8) for bullet in bullets],
            bulletType="bullet",
            start="circle",
            leftIndent=14,
        )
    )


def table_rows(rows, style):
    return [[p(str(cell), style) for cell in row] for row in rows]


def style_table(header=True):
    commands = [
        ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#bbbbbb")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f7f7f7")]),
    ]
    if header:
        commands.extend(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#222222")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONT", (0, 0), (-1, 0), "Helvetica-Bold", 7.8),
            ]
        )
    return TableStyle(commands)


def build_pdf() -> None:
    st = styles()
    doc = SimpleDocTemplate(
        str(OUTPUT_PDF),
        pagesize=letter,
        rightMargin=0.52 * inch,
        leftMargin=0.52 * inch,
        topMargin=0.52 * inch,
        bottomMargin=0.52 * inch,
    )
    story = []

    story.append(Paragraph("Intermediate Macroeconomics Study Guide", st["Title"]))
    story.append(Paragraph("Mankiw 11e aligned review, guided by the attached practice final", st["Subtitle"]))
    story.append(Spacer(1, 0.12 * inch))
    story.append(
        p(
            "This guide is comprehensive enough to review the main Intermediate Macro models, but compact enough for final-exam prep. "
            "It emphasizes the practice final's IS-LM, AD, and Mundell-Fleming style of questions.",
            st["Normal"],
        )
    )
    story.append(Spacer(1, 0.12 * inch))

    story.append(Paragraph("High-Yield Course Review", st["Heading1"]))
    for section in GUIDE_SECTIONS:
        story.append(Paragraph(section["title"], st["Heading2"]))
        add_bullets(story, section["bullets"], st["Small"])
        story.append(Spacer(1, 0.045 * inch))

    story.append(PageBreak())
    story.append(Paragraph("Formula Sheet", st["Heading1"]))
    formula_table = Table(table_rows(FORMULAS, st["Small"]), colWidths=[1.25 * inch, 2.35 * inch, 3.35 * inch], repeatRows=1)
    formula_table.setStyle(style_table())
    story.append(formula_table)
    story.append(Spacer(1, 0.15 * inch))

    story.append(Paragraph("Policy Effects You Should Be Able to Explain", st["Heading1"]))
    policy_table = Table(table_rows(POLICY_TABLE, st["Small"]), colWidths=[1.25 * inch, 1.65 * inch, 2.0 * inch, 2.0 * inch], repeatRows=1)
    policy_table.setStyle(style_table())
    story.append(policy_table)
    story.append(Spacer(1, 0.15 * inch))

    story.append(Paragraph("Common Problem Recipes", st["Heading1"]))
    for title, steps in PROBLEM_RECIPES:
        story.append(Paragraph(title, st["Heading2"]))
        add_bullets(story, steps, st["Small"])
        story.append(Spacer(1, 0.04 * inch))

    story.append(Paragraph("Exam Tips", st["Heading1"]))
    add_bullets(story, EXAM_TIPS, st["Small"])

    story.append(PageBreak())
    story.append(Paragraph("Practice Check", st["Heading1"]))
    story.append(p("Use these to test whether you can apply the models, not just recognize terms.", st["Normal"]))
    story.append(Spacer(1, 0.08 * inch))
    answer_rows = []
    for idx, question in enumerate(PRACTICE_QUESTIONS, start=1):
        story.append(p(f"{idx}. {question['prompt']}", st["Question"]))
        for choice_idx, choice in enumerate(question["choices"]):
            choice_letter = chr(ord("A") + choice_idx)
            story.append(p(f"{choice_letter}. {choice}", st["Choice"]))
        answer_letter = question["answer"]
        answer_text = question["choices"][ord(answer_letter) - ord("A")]
        answer_rows.append([str(idx), answer_letter, answer_text])
        story.append(Spacer(1, 0.02 * inch))

    story.append(PageBreak())
    story.append(Paragraph("Short Answer Practice", st["Heading1"]))
    for idx, question in enumerate(SHORT_ANSWER, start=1):
        story.append(p(f"SA{idx}. {question['prompt']}", st["Question"]))
        story.append(Spacer(1, 0.22 * inch))

    story.append(PageBreak())
    story.append(Paragraph("Answer Key", st["Heading1"]))
    key_table = Table(table_rows([["#", "Ans", "Correct answer"]] + answer_rows, st["Small"]), colWidths=[0.42 * inch, 0.42 * inch, 6.1 * inch], repeatRows=1)
    key_table.setStyle(style_table())
    story.append(key_table)
    story.append(Spacer(1, 0.13 * inch))
    story.append(Paragraph("Short Answer", st["Heading2"]))
    for idx, question in enumerate(SHORT_ANSWER, start=1):
        story.append(p(f"SA{idx}. {question['answer']}", st["Small"]))
        story.append(Spacer(1, 0.04 * inch))

    doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)


def write_markdown() -> None:
    lines = [
        "# Intermediate Macroeconomics Study Guide",
        "",
        "Mankiw 11e aligned review, guided by the attached practice final.",
        "",
        "This guide is comprehensive enough to review the main Intermediate Macro models, but compact enough for final-exam prep.",
        "",
        "## High-Yield Course Review",
        "",
    ]
    for section in GUIDE_SECTIONS:
        lines.append(f"### {section['title']}")
        for bullet in section["bullets"]:
            lines.append(f"- {bullet}")
        lines.append("")

    lines.extend(["## Formula Sheet", "", "| Concept | Formula / rule | Use |", "|---|---|---|"])
    for row in FORMULAS[1:]:
        lines.append("| " + " | ".join(row) + " |")
    lines.append("")

    lines.extend(
        [
            "## Policy Effects You Should Be Able to Explain",
            "",
            "| Policy / shock | Closed IS-LM short run | Small open floating | Small open fixed |",
            "|---|---|---|---|",
        ]
    )
    for row in POLICY_TABLE[1:]:
        lines.append("| " + " | ".join(row) + " |")
    lines.append("")

    lines.append("## Common Problem Recipes")
    lines.append("")
    for title, steps in PROBLEM_RECIPES:
        lines.append(f"### {title}")
        for step in steps:
            lines.append(f"- {step}")
        lines.append("")

    lines.append("## Exam Tips")
    for tip in EXAM_TIPS:
        lines.append(f"- {tip}")
    lines.append("")

    lines.append("## Practice Check")
    lines.append("")
    answer_rows = []
    for idx, question in enumerate(PRACTICE_QUESTIONS, start=1):
        lines.append(f"{idx}. {question['prompt']}")
        for choice_idx, choice in enumerate(question["choices"]):
            choice_letter = chr(ord("A") + choice_idx)
            lines.append(f"   {choice_letter}. {choice}")
        answer_letter = question["answer"]
        answer_text = question["choices"][ord(answer_letter) - ord("A")]
        answer_rows.append((idx, answer_letter, answer_text))
        lines.append("")

    lines.append("## Short Answer Practice")
    lines.append("")
    for idx, question in enumerate(SHORT_ANSWER, start=1):
        lines.append(f"SA{idx}. {question['prompt']}")
        lines.append("")

    lines.append("## Answer Key")
    lines.append("")
    lines.append("| # | Answer | Correct answer |")
    lines.append("|---|---|---|")
    for idx, answer_letter, answer_text in answer_rows:
        lines.append(f"| {idx} | {answer_letter} | {answer_text} |")
    lines.append("")
    lines.append("### Short Answer")
    lines.append("")
    for idx, question in enumerate(SHORT_ANSWER, start=1):
        lines.append(f"SA{idx}. {question['answer']}")
        lines.append("")

    OUTPUT_MD.write_text("\n".join(lines), encoding="utf-8")


def validate_content() -> None:
    if len(GUIDE_SECTIONS) != 12:
        raise ValueError(f"Expected 12 guide sections, found {len(GUIDE_SECTIONS)}")
    if len(FORMULAS) != 14:
        raise ValueError(f"Expected formula header plus 14 formula rows, found {len(FORMULAS)}")
    if len(POLICY_TABLE) != 6:
        raise ValueError(f"Expected policy header plus 6 policy rows, found {len(POLICY_TABLE)}")
    if len(PRACTICE_QUESTIONS) != 20:
        raise ValueError(f"Expected 20 practice questions, found {len(PRACTICE_QUESTIONS)}")
    if len(SHORT_ANSWER) != 5:
        raise ValueError(f"Expected 5 short-answer prompts, found {len(SHORT_ANSWER)}")
    for question in PRACTICE_QUESTIONS:
        if len(question["choices"]) != 4:
            raise ValueError(f"Question does not have four choices: {question['prompt']}")
        if question["answer"] not in {"A", "B", "C", "D"}:
            raise ValueError(f"Invalid answer letter: {question['answer']}")


if __name__ == "__main__":
    validate_content()
    write_markdown()
    build_pdf()
    print(f"Wrote {OUTPUT_PDF} and {OUTPUT_MD}")
