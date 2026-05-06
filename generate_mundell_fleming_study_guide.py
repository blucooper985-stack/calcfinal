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


OUTPUT_PDF = Path("mundell_fleming_study_guide.pdf")
OUTPUT_MD = Path("mundell_fleming_study_guide.md")


GUIDE_SECTIONS = [
    {
        "title": "1. Open-economy national income identities",
        "bullets": [
            "Open-economy spending identity: Y = C + I + G + NX.",
            "Net exports: NX = X - IM = Y - (C + I + G).",
            "National saving: S = Y - C - G, so NX = (Y - C - G) - I = S - I.",
            "Key interpretation: trade balance = net capital outflow.",
            "Trade surplus: NX > 0, output exceeds spending, exports exceed imports, S > I, net lender.",
            "Trade deficit: NX < 0, spending exceeds output, imports exceed exports, S < I, net borrower.",
        ],
    },
    {
        "title": "2. Small open economy and exchange rates",
        "bullets": [
            "Small open economy assumption: domestic and foreign bonds are perfect substitutes.",
            "Perfect capital mobility means no restrictions on international trade in assets.",
            "Because the economy is small, it cannot affect the world interest rate r*.",
            "Together, these imply r = r*, with r* treated as exogenous.",
            "Nominal exchange rate e = foreign currency per unit of domestic currency.",
            "If e rises, the domestic currency appreciates; if e falls, it depreciates.",
            "An appreciation makes domestic goods more expensive to foreigners and foreign goods cheaper domestically, reducing NX.",
        ],
    },
    {
        "title": "3. The Mundell-Fleming model",
        "bullets": [
            "The model is the IS-LM model adapted for a small open economy with perfect capital mobility.",
            "It takes the price level P as fixed in the short run.",
            "IS*: Y = C(Y - T) + I(r*) + G + NX(e).",
            "LM*: M/P = L(r*, Y).",
            "IS* is drawn for a given r*. Lower e -> higher NX -> higher Y.",
            "LM* is vertical in (Y, e) space because, given r*, only one Y equates real money supply and money demand.",
            "Equilibrium occurs where IS* and LM* intersect.",
        ],
    },
    {
        "title": "4. Floating exchange rates",
        "bullets": [
            "Floating exchange rate: e adjusts freely to changing economic conditions.",
            "Fiscal expansion shifts IS* right, but Y stays fixed by LM*. Result: e rises, NX falls, Y unchanged.",
            "Fiscal crowding out differs from the closed economy: it crowds out net exports through appreciation, not investment through higher r.",
            "Monetary expansion shifts LM* right. Result: e falls, NX rises, Y rises.",
            "Trade restriction shifts IS* right by raising NX at any given e. Result: e rises, exports fall, imports fall, NX unchanged, Y unchanged.",
            "Import restrictions under floating rates reduce the volume of trade and create sectoral shifts, but do not reduce the trade deficit or raise total employment.",
        ],
    },
    {
        "title": "5. Fixed exchange rates",
        "bullets": [
            "Fixed exchange rate: the central bank buys or sells domestic currency for foreign currency at a predetermined rate.",
            "In Mundell-Fleming, the central bank shifts LM* as needed to keep e fixed.",
            "Fiscal expansion puts upward pressure on e. To prevent appreciation, the central bank sells domestic currency, increasing M and shifting LM* right. Result: Y rises.",
            "Monetary expansion initially puts downward pressure on e. To defend the peg, the central bank buys domestic currency, reducing M back. Result: no change in Y.",
            "Import restriction puts upward pressure on e. To defend the peg, the central bank sells domestic currency, increasing M. Result: Y rises and NX rises.",
            "Under fixed rates, monetary policy is no longer available for independent stabilization because it is used to maintain the peg.",
        ],
    },
    {
        "title": "6. Interest-rate differentials and risk premiums",
        "bullets": [
            "Domestic interest rates can differ from r* because of country risk and expected exchange-rate changes.",
            "Country risk: lenders demand compensation for default or political/economic turmoil.",
            "Expected depreciation: lenders demand compensation if the currency is expected to lose value.",
            "Model with risk premium: r = r* + theta.",
            "An increase in theta raises r, lowers investment, and shifts IS* left.",
            "An increase in theta also lowers money demand at any given Y, so LM* shifts right in the basic model.",
            "Basic model result: e falls and Y rises, but the Y increase is not reliable in reality.",
        ],
    },
    {
        "title": "7. Why risk shocks may reduce output in reality",
        "bullets": [
            "The central bank may reduce M to prevent depreciation, shifting LM* left.",
            "Depreciation can raise import prices, increasing P and reducing real money balances M/P.",
            "Consumers may respond to risk by holding more money, increasing money demand.",
            "Any of these effects can offset the simple model's rightward LM* shift.",
        ],
    },
    {
        "title": "8. Currency crisis case studies",
        "bullets": [
            "Mexican peso crisis: political turmoil and higher U.S. interest rates raised Mexico's risk premium in 1994.",
            "Downward pressure on the peso forced Mexico's central bank to use dollar reserves to defend the fixed exchange rate.",
            "Reserves fell sharply; after a surprise devaluation, investors dumped Mexican assets and the peg was abandoned.",
            "The U.S. and IMF created a $50 billion credit line in 1995, helping restore confidence after a severe recession.",
            "Southeast Asian crisis: banking problems reduced confidence, raised risk premiums, lowered stock prices, triggered capital outflows, and depressed exchange rates.",
        ],
    },
    {
        "title": "9. Fixed versus floating exchange rates",
        "bullets": [
            "Argument for floating: monetary policy can target domestic goals such as stable growth and low inflation.",
            "Arguments for fixed: less exchange-rate uncertainty and a discipline device against excessive money growth.",
            "Currency board: commits to backing domestic currency with foreign reserves to strengthen credibility.",
            "Dollarization: a country gives up its domestic currency and uses another country's currency, losing control over money creation.",
            "Impossible trinity: a country cannot simultaneously have fixed exchange rates, free capital mobility, and independent monetary policy.",
        ],
    },
    {
        "title": "10. Mundell-Fleming and aggregate demand",
        "bullets": [
            "To derive AD, allow P to vary while using IS*: Y = C(Y - T) + I(r*) + G + NX(epsilon) and LM*: M/P = L(r*, Y).",
            "If P rises, real money balances M/P fall.",
            "Lower M/P shifts LM* left, causing the real exchange rate epsilon to appreciate.",
            "Appreciation reduces NX, so Y falls. This is why AD slopes downward.",
            "Short run to long run: if Y is below natural output, downward pressure on P raises M/P, depreciates the currency, raises NX, and raises Y.",
            "Large open economy: between closed and small open cases. Monetary expansion lowers r and raises I somewhat, and depreciates the currency and raises NX somewhat.",
        ],
    },
]


POLICY_TABLE = [
    ["Policy", "Floating: Y", "Floating: e", "Floating: NX", "Fixed: Y", "Fixed: e", "Fixed: NX"],
    ["Fiscal expansion", "0", "up", "down", "up", "0", "0"],
    ["Monetary expansion", "up", "down", "up", "0", "0", "0"],
    ["Import restriction", "0", "up", "0", "up", "0", "up"],
]


EXAM_TIPS = [
    "Always identify the exchange-rate regime first. The same policy can have opposite effectiveness under fixed versus floating rates.",
    "Remember the exchange-rate definition in these slides: e is foreign currency per unit domestic currency, so e up means appreciation.",
    "For floating rates, LM* pins down Y; IS* shocks mainly move e.",
    "For fixed rates, e is pinned down by central bank intervention; defending the peg changes M and shifts LM*.",
    "Trade restrictions under floating rates do not improve NX because appreciation offsets the direct import reduction.",
    "Use NX = S - I to connect trade deficits to international borrowing.",
]


MULTIPLE_CHOICE = [
    {
        "prompt": "Which identity links the trade balance to saving and investment?",
        "choices": ["NX = I - S", "NX = S - I", "NX = C + I + G", "NX = M/P"],
        "answer": "B",
    },
    {
        "prompt": "If a country has NX < 0, then it is best described as a:",
        "choices": ["net lender with S > I", "net borrower with S < I", "net lender with S < I", "country with exports greater than imports"],
        "answer": "B",
    },
    {
        "prompt": "In the small open economy model with perfect capital mobility, the domestic interest rate equals:",
        "choices": ["the inflation rate", "the tax rate", "the world interest rate r*", "the nominal exchange rate e"],
        "answer": "C",
    },
    {
        "prompt": "In these slides, an increase in e means the domestic currency:",
        "choices": ["depreciates", "appreciates", "has no change in value", "must be fixed by law"],
        "answer": "B",
    },
    {
        "prompt": "Why is LM* vertical in the Mundell-Fleming diagram?",
        "choices": [
            "Because NX is independent of e",
            "Because fiscal policy cannot shift IS*",
            "Because for a given r*, only one Y clears the money market",
            "Because investment is zero in an open economy",
        ],
        "answer": "C",
    },
    {
        "prompt": "A decrease in e affects the IS* curve through which channel?",
        "choices": ["Lower e -> lower NX -> lower Y", "Lower e -> higher NX -> higher Y", "Lower e -> higher r* -> lower I", "Lower e -> lower M/P"],
        "answer": "B",
    },
    {
        "prompt": "Under floating exchange rates, a fiscal expansion causes:",
        "choices": ["Y up and e down", "Y unchanged and e up", "Y down and e down", "Y up and e unchanged"],
        "answer": "B",
    },
    {
        "prompt": "Under floating exchange rates, fiscal policy crowds out:",
        "choices": ["investment through a higher interest rate", "net exports through exchange-rate appreciation", "money demand through lower prices", "taxes through higher imports"],
        "answer": "B",
    },
    {
        "prompt": "Under floating exchange rates, a monetary expansion causes:",
        "choices": ["Y up, e down, NX up", "Y unchanged, e up, NX down", "Y down, e up, NX down", "Y unchanged, e unchanged, NX unchanged"],
        "answer": "A",
    },
    {
        "prompt": "Under floating exchange rates, an import restriction ultimately causes:",
        "choices": ["Y up and NX up", "Y unchanged and NX unchanged", "Y down and NX down", "Y up and e down"],
        "answer": "B",
    },
    {
        "prompt": "Under fixed exchange rates, a fiscal expansion is effective because the central bank must:",
        "choices": ["sell domestic currency, increasing M", "buy domestic currency, decreasing M", "raise taxes automatically", "allow e to rise"],
        "answer": "A",
    },
    {
        "prompt": "Under fixed exchange rates, an attempted monetary expansion leads to:",
        "choices": ["a permanent increase in Y", "a permanent depreciation", "central bank intervention that reverses the money increase", "a lower risk premium"],
        "answer": "C",
    },
    {
        "prompt": "Under fixed exchange rates, an import restriction causes:",
        "choices": ["Y up and NX up", "Y unchanged and NX unchanged", "Y down and e down", "Y up and e up"],
        "answer": "A",
    },
    {
        "prompt": "Which policy is most effective at changing output under floating exchange rates in this model?",
        "choices": ["Fiscal expansion", "Monetary expansion", "Import restriction", "A tariff with no exchange-rate response"],
        "answer": "B",
    },
    {
        "prompt": "Which policy is unavailable for independent output stabilization under fixed exchange rates?",
        "choices": ["Fiscal policy", "Trade policy", "Monetary policy", "Government purchases"],
        "answer": "C",
    },
    {
        "prompt": "Interest-rate differentials are represented in the slides as:",
        "choices": ["r = r* - theta", "r = r* + theta", "r = e + NX", "r = M/P"],
        "answer": "B",
    },
    {
        "prompt": "An increase in the risk premium theta directly causes:",
        "choices": ["lower r and higher I", "higher r and lower I", "higher NX at every e with no change in r", "a guaranteed fall in Y"],
        "answer": "B",
    },
    {
        "prompt": "In the basic Mundell-Fleming model, an increase in theta shifts:",
        "choices": ["IS* right and LM* left", "IS* left and LM* right", "both curves left", "both curves right"],
        "answer": "B",
    },
    {
        "prompt": "Why might income fail to rise after an increase in theta in reality?",
        "choices": [
            "The central bank may reduce M to prevent depreciation",
            "Imports must become cheaper",
            "Money demand must fall to zero",
            "Investment must rise automatically",
        ],
        "answer": "A",
    },
    {
        "prompt": "A major lesson of the Mexican peso crisis is that a fixed exchange rate is vulnerable when:",
        "choices": ["foreign reserves are depleted", "risk premiums are zero", "capital flows are restricted completely", "exports equal imports"],
        "answer": "A",
    },
    {
        "prompt": "The Southeast Asian crisis involved capital outflows that tended to:",
        "choices": ["raise exchange rates and stock prices", "depress exchange rates and stock prices", "eliminate risk premiums", "increase U.S. GDP only"],
        "answer": "B",
    },
    {
        "prompt": "A main argument for floating exchange rates is that they:",
        "choices": ["remove all exchange-rate uncertainty", "allow monetary policy to pursue domestic goals", "make monetary policy impossible", "require dollarization"],
        "answer": "B",
    },
    {
        "prompt": "The impossible trinity says a country cannot simultaneously have:",
        "choices": [
            "saving, investment, and net exports",
            "fixed exchange rates, free capital mobility, and independent monetary policy",
            "exports, imports, and government spending",
            "fiscal policy, trade policy, and a central bank",
        ],
        "answer": "B",
    },
    {
        "prompt": "Why does the AD curve slope downward in the open-economy Mundell-Fleming framework?",
        "choices": [
            "Higher P raises M/P and increases NX",
            "Higher P lowers M/P, appreciates the currency, lowers NX, and lowers Y",
            "Higher P lowers taxes and raises consumption",
            "Higher P lowers r* directly",
        ],
        "answer": "B",
    },
]


SHORT_ANSWER = [
    {
        "prompt": "Derive the relationship NX = S - I from the open-economy national income identity.",
        "answer": "Start with Y = C + I + G + NX. Rearrange: NX = Y - C - I - G = (Y - C - G) - I. Since S = Y - C - G, NX = S - I.",
    },
    {
        "prompt": "Explain why fiscal policy is ineffective at changing output under floating exchange rates.",
        "answer": "A fiscal expansion shifts IS* right, creating upward pressure on e. The appreciation reduces NX enough to offset the fiscal expansion. LM* fixes Y for a given M/P and r*, so output is unchanged.",
    },
    {
        "prompt": "Explain why monetary policy is effective under floating exchange rates.",
        "answer": "A monetary expansion raises M/P and shifts LM* right. Output rises, the exchange rate depreciates, NX increases, and aggregate demand rises.",
    },
    {
        "prompt": "Why can import restrictions fail to reduce a trade deficit under floating rates?",
        "answer": "They initially raise NX at any e, shifting IS* right, but the currency appreciates. Appreciation lowers exports and offsets the import reduction, leaving NX unchanged while total trade falls.",
    },
    {
        "prompt": "Why is monetary policy ineffective under fixed exchange rates?",
        "answer": "An attempted monetary expansion lowers e. To keep e fixed, the central bank buys domestic currency and sells foreign reserves, reducing M back to its original level.",
    },
    {
        "prompt": "What is the role of foreign reserves in defending a fixed exchange rate?",
        "answer": "The central bank must use foreign reserves to buy domestic currency when the domestic currency is under depreciation pressure. If reserves run out, the peg becomes hard or impossible to defend.",
    },
    {
        "prompt": "State the impossible trinity and connect it to the Mundell-Fleming model.",
        "answer": "A country cannot have fixed exchange rates, free capital mobility, and independent monetary policy all at once. In Mundell-Fleming with perfect capital mobility, fixing e forces the central bank to adjust M to defend the peg, so monetary independence is lost.",
    },
    {
        "prompt": "How is a large open economy different from the small open economy case?",
        "answer": "A large open economy can influence world interest rates, so it lies between closed and small-open cases. A monetary expansion can raise investment through a lower interest rate and raise NX through depreciation, but both effects are muted compared with the polar cases.",
    },
]


def styles():
    base = getSampleStyleSheet()
    base["Title"].alignment = TA_CENTER
    base["Title"].fontSize = 21
    base["Title"].leading = 25
    base["Heading1"].fontSize = 15
    base["Heading1"].leading = 18
    base["Heading2"].fontSize = 12
    base["Heading2"].leading = 15
    base["Normal"].fontSize = 9.2
    base["Normal"].leading = 12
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
            fontSize=8,
            leading=10,
        )
    )
    base.add(
        ParagraphStyle(
            name="Question",
            parent=base["Normal"],
            fontSize=9.2,
            leading=12,
            spaceBefore=4,
            spaceAfter=2,
        )
    )
    base.add(
        ParagraphStyle(
            name="Choice",
            parent=base["Normal"],
            fontSize=8.6,
            leading=11,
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


def table_with_paragraphs(rows, style):
    return [[p(str(cell), style) for cell in row] for row in rows]


def build_pdf() -> None:
    st = styles()
    doc = SimpleDocTemplate(
        str(OUTPUT_PDF),
        pagesize=letter,
        rightMargin=0.55 * inch,
        leftMargin=0.55 * inch,
        topMargin=0.55 * inch,
        bottomMargin=0.55 * inch,
    )
    story = []

    story.append(Paragraph("Mundell-Fleming Study Guide", st["Title"]))
    story.append(Paragraph("Open economy, exchange-rate regimes, policy effects, and currency crises", st["Subtitle"]))
    story.append(Spacer(1, 0.15 * inch))
    story.append(
        p(
            "Based on the uploaded Slides11_MundellFleming.pdf. Use this for quick review, exam prep, and practice.",
            st["Normal"],
        )
    )
    story.append(Spacer(1, 0.15 * inch))
    story.append(Paragraph("High-Yield Summary", st["Heading1"]))

    for section in GUIDE_SECTIONS:
        story.append(Paragraph(section["title"], st["Heading2"]))
        add_bullets(story, section["bullets"], st["Small"])
        story.append(Spacer(1, 0.06 * inch))

    story.append(PageBreak())
    story.append(Paragraph("Policy Effects to Memorize", st["Heading1"]))
    story.append(p("This table is the fastest way to compare floating and fixed exchange-rate regimes.", st["Normal"]))
    story.append(Spacer(1, 0.1 * inch))
    policy_table = Table(
        table_with_paragraphs(POLICY_TABLE, st["Small"]),
        colWidths=[1.25 * inch, 0.75 * inch, 0.75 * inch, 0.8 * inch, 0.75 * inch, 0.75 * inch, 0.8 * inch],
        repeatRows=1,
    )
    policy_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#222222")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONT", (0, 0), (-1, 0), "Helvetica-Bold", 8),
                ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#bbbbbb")),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f7f7f7")]),
            ]
        )
    )
    story.append(policy_table)
    story.append(Spacer(1, 0.2 * inch))
    story.append(Paragraph("Exam Tips", st["Heading1"]))
    add_bullets(story, EXAM_TIPS, st["Small"])

    story.append(PageBreak())
    story.append(Paragraph("Practice Questions: Multiple Choice", st["Heading1"]))
    answer_rows = []
    for idx, question in enumerate(MULTIPLE_CHOICE, start=1):
        story.append(p(f"{idx}. {question['prompt']}", st["Question"]))
        for choice_idx, choice in enumerate(question["choices"]):
            choice_letter = chr(ord("A") + choice_idx)
            story.append(p(f"{choice_letter}. {choice}", st["Choice"]))
        answer_letter = question["answer"]
        answer_text = question["choices"][ord(answer_letter) - ord("A")]
        answer_rows.append([str(idx), answer_letter, answer_text])
        story.append(Spacer(1, 0.03 * inch))

    story.append(PageBreak())
    story.append(Paragraph("Practice Questions: Short Answer", st["Heading1"]))
    for idx, question in enumerate(SHORT_ANSWER, start=1):
        story.append(p(f"SA{idx}. {question['prompt']}", st["Question"]))
        story.append(Spacer(1, 0.28 * inch))

    story.append(PageBreak())
    story.append(Paragraph("Answer Key", st["Heading1"]))
    story.append(Paragraph("Multiple Choice", st["Heading2"]))
    key_table = Table(
        table_with_paragraphs([["#", "Ans", "Correct answer"]] + answer_rows, st["Small"]),
        colWidths=[0.45 * inch, 0.45 * inch, 6.0 * inch],
        repeatRows=1,
    )
    key_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#222222")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONT", (0, 0), (-1, 0), "Helvetica-Bold", 8),
                ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#bbbbbb")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f7f7f7")]),
            ]
        )
    )
    story.append(key_table)
    story.append(Spacer(1, 0.16 * inch))
    story.append(Paragraph("Short Answer", st["Heading2"]))
    for idx, question in enumerate(SHORT_ANSWER, start=1):
        story.append(p(f"SA{idx}. {question['answer']}", st["Small"]))
        story.append(Spacer(1, 0.05 * inch))

    doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)


def write_markdown() -> None:
    lines = [
        "# Mundell-Fleming Study Guide",
        "",
        "Open economy, exchange-rate regimes, policy effects, and currency crises.",
        "",
        "Based on the uploaded `Slides11_MundellFleming.pdf`.",
        "",
        "## High-Yield Summary",
        "",
    ]

    for section in GUIDE_SECTIONS:
        lines.append(f"### {section['title']}")
        for bullet in section["bullets"]:
            lines.append(f"- {bullet}")
        lines.append("")

    lines.extend(
        [
            "## Policy Effects to Memorize",
            "",
            "| Policy | Floating: Y | Floating: e | Floating: NX | Fixed: Y | Fixed: e | Fixed: NX |",
            "|---|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for row in POLICY_TABLE[1:]:
        lines.append("| " + " | ".join(row) + " |")
    lines.append("")

    lines.append("## Exam Tips")
    for tip in EXAM_TIPS:
        lines.append(f"- {tip}")
    lines.append("")

    lines.append("## Practice Questions: Multiple Choice")
    lines.append("")
    answer_rows = []
    for idx, question in enumerate(MULTIPLE_CHOICE, start=1):
        lines.append(f"{idx}. {question['prompt']}")
        for choice_idx, choice in enumerate(question["choices"]):
            letter = chr(ord("A") + choice_idx)
            lines.append(f"   {letter}. {choice}")
        answer_letter = question["answer"]
        answer_text = question["choices"][ord(answer_letter) - ord("A")]
        answer_rows.append((idx, answer_letter, answer_text))
        lines.append("")

    lines.append("## Practice Questions: Short Answer")
    lines.append("")
    for idx, question in enumerate(SHORT_ANSWER, start=1):
        lines.append(f"SA{idx}. {question['prompt']}")
        lines.append("")

    lines.append("## Answer Key")
    lines.append("")
    lines.append("### Multiple Choice")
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
    if len(GUIDE_SECTIONS) != 10:
        raise ValueError(f"Expected 10 guide sections, found {len(GUIDE_SECTIONS)}")
    if len(POLICY_TABLE) != 4:
        raise ValueError("Expected one policy table header plus three policy rows")
    if len(MULTIPLE_CHOICE) != 24:
        raise ValueError(f"Expected 24 multiple-choice questions, found {len(MULTIPLE_CHOICE)}")
    if len(SHORT_ANSWER) != 8:
        raise ValueError(f"Expected 8 short-answer questions, found {len(SHORT_ANSWER)}")
    for question in MULTIPLE_CHOICE:
        if len(question["choices"]) != 4:
            raise ValueError(f"Question does not have four choices: {question['prompt']}")
        if question["answer"] not in {"A", "B", "C", "D"}:
            raise ValueError(f"Invalid answer letter: {question['answer']}")


if __name__ == "__main__":
    validate_content()
    write_markdown()
    build_pdf()
    print(f"Wrote {OUTPUT_PDF} and {OUTPUT_MD}")
