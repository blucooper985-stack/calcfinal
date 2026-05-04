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


OUTPUT_PDF = Path("calc_2_final_study_guide.pdf")
OUTPUT_MD = Path("calc_2_final_study_guide.md")


CHEAT_SHEET = [
    (
        "1. Basic integration",
        [
            "Power rule: int x^n dx = x^(n+1)/(n+1) + C for n != -1.",
            "Log rule: int 1/x dx = ln|x| + C.",
            "Exponential rules: int e^(kx) dx = e^(kx)/k + C; int a^x dx = a^x/ln(a) + C.",
            "Definite integrals use F(b)-F(a). Keep constants only for indefinite integrals.",
        ],
    ),
    (
        "2. Integration by parts",
        [
            "Formula: int u dv = uv - int v du.",
            "Choose u with LIATE: Log, Inverse trig, Algebraic, Trig, Exponential.",
            "Common setup: int x e^x dx uses u=x and dv=e^x dx.",
            "For int ln(x) dx, use u=ln(x), dv=dx.",
        ],
    ),
    (
        "3. Substitution, average value, and applications",
        [
            "u-substitution reverses the Chain Rule: choose u as the inside expression and replace du.",
            "Average value on [a,b]: f_avg = (1/(b-a)) int_a^b f(x) dx.",
            "Net change/displacement: int_a^b rate(t) dt.",
            "If bounds are in x, change them to u-bounds or convert back to x before evaluating.",
        ],
    ),
    (
        "4. Integration by logarithms",
        [
            "Log-form integrals: int f'(x)/f(x) dx = ln|f(x)| + C.",
            "int tan x dx = -ln|cos x| + C = ln|sec x| + C.",
            "int cot x dx = ln|sin x| + C.",
            "Always use absolute value inside ln for antiderivatives when the input can be negative.",
        ],
    ),
    (
        "5. Partial fractions",
        [
            "Partial fractions require factoring the denominator first.",
            "Repeated linear factor (x-a)^k gives A1/(x-a) + A2/(x-a)^2 + ... + Ak/(x-a)^k.",
            "Irreducible quadratic ax^2+bx+c gives (Ax+B)/(ax^2+bx+c).",
            "After decomposing, integrate terms like A/(x-a) as A ln|x-a|.",
        ],
    ),
    (
        "6. Improper integrals",
        [
            "Infinite interval: int_a^infty f(x) dx = lim_{b->infty} int_a^b f(x) dx.",
            "Vertical asymptote at a: int_a^b f(x) dx = lim_{t->a+} int_t^b f(x) dx.",
            "p-test: int_1^infty 1/x^p dx converges if p > 1 and diverges if p <= 1.",
            "Near zero: int_0^1 1/x^p dx converges if p < 1 and diverges if p >= 1.",
        ],
    ),
    (
        "7. Area between two curves",
        [
            "Area between curves: int_a^b (top - bottom) dx, or int_c^d (right - left) dy.",
            "Find intersections first unless the interval is already given.",
            "If top/bottom switches, split the integral at the crossing point.",
            "Area is nonnegative; use absolute difference if needed.",
        ],
    ),
    (
        "8. Solids of revolution",
        [
            "Disks/washers about a horizontal or vertical axis: V = pi int (R^2 - r^2) d(variable).",
            "Shells: V = 2pi int (radius)(height) d(variable). Shells are parallel to the axis of rotation.",
            "Radius is distance to the axis of rotation; height is top-bottom or right-left.",
            "Sketch first; intersections usually become bounds.",
        ],
    ),
    (
        "9. Separable differential equations",
        [
            "Separable DE: dy/dx = g(x)h(y). Move y terms with dy and x terms with dx, then integrate.",
            "Example pattern: dy/dx = ky gives y = Ce^(kx).",
            "Do not forget the constant of integration before applying an initial condition.",
            "If y appears in a denominator, note any lost constant/equilibrium solutions.",
        ],
    ),
    (
        "10. First-order linear differential equations",
        [
            "First-order linear form: y' + p(x)y = q(x).",
            "Integrating factor: mu(x) = e^(int p(x) dx). Then (mu y)' = mu q(x).",
            "Solution form: y = (int mu(x)q(x) dx + C)/mu(x).",
            "Use initial conditions after finding the general solution.",
        ],
    ),
    (
        "11. Geometric series",
        [
            "Geometric series: sum_{n=0}^infty ar^n = a/(1-r), converges when |r| < 1.",
            "If a series starts at n=k, identify the first term a_k and use a_k/(1-r).",
            "If |r| >= 1, the infinite geometric series diverges.",
            "For sum ((x-c)/R)^n, convergence is usually |x-c| < R before endpoint checks.",
        ],
    ),
    (
        "12. Power series",
        [
            "Use the ratio test to find radius R; always test endpoints separately.",
            "Interval of convergence is centered at c for powers (x-c)^n.",
            "At endpoints, substitute the endpoint into the original series, then test that number series.",
            "Common tests at endpoints: p-series, alternating series, and geometric series.",
        ],
    ),
    (
        "13. Maclaurin series",
        [
            "Maclaurin series: e^x = sum x^n/n!, sin x = x - x^3/3! + x^5/5! - ..., cos x = 1 - x^2/2! + x^4/4! - ...",
            "ln(1+x) = x - x^2/2 + x^3/3 - x^4/4 + ... for -1 < x <= 1.",
            "1/(1-x) = 1 + x + x^2 + x^3 + ... for |x| < 1.",
            "Substitute carefully: e^(2x), sin(3x), and ln(1+2x) replace x in the known series.",
        ],
    ),
    (
        "14. Functions of several variables",
        [
            "Domain checks: square roots need inside >= 0; logs need inside > 0; denominators cannot be 0.",
            "Level curves set f(x,y)=constant and describe traces in the xy-plane.",
            "For z=f(x,y), plug in the ordered pair exactly as written.",
            "Boundary restrictions can combine, such as log input > 0 and denominator != 0.",
        ],
    ),
    (
        "15. Partial derivatives",
        [
            "Partial derivative f_x treats y as constant; f_y treats x as constant.",
            "Use the same product, quotient, and chain rules from single-variable calculus.",
            "For e^(xy), f_x = y e^(xy) and f_y = x e^(xy).",
            "For ln(g(x,y)), f_x = g_x/g and f_y = g_y/g.",
        ],
    ),
    (
        "16. Higher order partial derivatives",
        [
            "Higher partials: f_xy means differentiate first with respect to x, then y.",
            "If second partials are continuous, f_xy = f_yx.",
            "Second derivative test uses f_xx, f_yy, and f_xy at a critical point.",
            "Keep track of which variable is constant at each differentiation step.",
        ],
    ),
    (
        "17. Extrema of functions of two variables",
        [
            "Critical points solve f_x = 0 and f_y = 0.",
            "Second derivative test: D = f_xx f_yy - (f_xy)^2. If D>0 and f_xx>0, local min; if D>0 and f_xx<0, local max; if D<0, saddle.",
            "If D=0, the test is inconclusive.",
            "Quadratic functions often have extrema at their vertex/critical point.",
        ],
    ),
    (
        "18. Extrema applications",
        [
            "Translate the story into an objective function, then set partial derivatives equal to zero.",
            "Check whether the model is concave down for a maximum or concave up for a minimum.",
            "For independent variables, solve f_x=0 and f_y=0 simultaneously.",
            "Use units carefully: many business problems use thousands of units or dollars.",
        ],
    ),
    (
        "19. Lagrange multipliers and applications",
        [
            "For constrained extrema, solve grad f = lambda grad g plus the constraint g(x,y)=0.",
            "For linear objective c dot x on a circle/sphere, the maximum occurs in the direction of c.",
            "For x+y fixed, products like xy are maximized when x=y.",
            "After finding candidate points, plug them into f and choose the requested max/min value.",
        ],
    ),
    (
        "20. Double integrals",
        [
            "Over rectangles: int_a^b int_c^d f(x,y) dy dx; integrate inside first.",
            "Over type I regions: a <= x <= b and g1(x) <= y <= g2(x).",
            "Over type II regions: c <= y <= d and h1(y) <= x <= h2(y).",
            "A double integral of 1 over a region gives its area.",
        ],
    ),
]


TOPICS = [
    {
        "title": "Basic Integration",
        "questions": [
            {
                "prompt": "Evaluate int_0^2 (3x^2 - 4x + 5) dx.",
                "choices": ["8", "10", "12", "14"],
                "answer": "B",
            },
            {
                "prompt": "Find int (6e^(2x) - 4/x) dx.",
                "choices": [
                    "6e^(2x) - 4ln|x| + C",
                    "12e^(2x) - 4ln|x| + C",
                    "3e^(2x) - 4ln|x| + C",
                    "3e^(2x) - 4/x^2 + C",
                ],
                "answer": "C",
            },
            {
                "prompt": "If v(t)=12t^2 - 6t and s(0)=4, find s(t).",
                "choices": [
                    "4t^3 - 3t^2 + 4",
                    "12t^3 - 6t^2 + 4",
                    "4t^3 - 6t^2 + 4",
                    "24t - 6",
                ],
                "answer": "A",
            },
            {
                "prompt": "Evaluate int_1^4 x^(-1/2) dx.",
                "choices": ["1", "3/2", "4", "2"],
                "answer": "D",
            },
        ],
    },
    {
        "title": "Integration by Parts",
        "questions": [
            {
                "prompt": "Find int x e^x dx.",
                "choices": [
                    "xe^x + e^x + C",
                    "e^x(x - 1) + C",
                    "x^2 e^x/2 + C",
                    "e^x/(x - 1) + C",
                ],
                "answer": "B",
            },
            {
                "prompt": "Evaluate int_0^1 x ln(x) dx.",
                "choices": ["-1/4", "1/4", "-1/2", "0"],
                "answer": "A",
            },
            {
                "prompt": "Evaluate int_0^(pi/2) x cos(x) dx.",
                "choices": ["pi/2 + 1", "1 - pi/2", "pi/2 - 1", "pi/4"],
                "answer": "C",
            },
            {
                "prompt": "Find int ln(x) dx for x>0.",
                "choices": [
                    "ln(x)/x + C",
                    "x ln(x) - x + C",
                    "x ln(x) + x + C",
                    "1/x + C",
                ],
                "answer": "B",
            },
        ],
    },
    {
        "title": "Integration by Substitution, Average Value, and Applications",
        "questions": [
            {
                "prompt": "Evaluate int_0^1 2x sqrt(x^2 + 1) dx.",
                "choices": [
                    "(2/3)(2sqrt(2) - 1)",
                    "sqrt(2) - 1",
                    "(1/3)(2sqrt(2) - 1)",
                    "2sqrt(2)",
                ],
                "answer": "A",
            },
            {
                "prompt": "Find the average value of f(x)=3x^2+1 on [0,2].",
                "choices": ["3", "4", "5", "6"],
                "answer": "C",
            },
            {
                "prompt": "Find int x/(x^2+4)^3 dx.",
                "choices": [
                    "-1/(4(x^2+4)^2) + C",
                    "1/(2(x^2+4)^2) + C",
                    "-1/(2(x^2+4)) + C",
                    "ln(x^2+4)/2 + C",
                ],
                "answer": "A",
            },
            {
                "prompt": "A particle has velocity v(t)=4t/(t^2+1). What is its displacement from t=0 to t=3?",
                "choices": ["ln(10)", "2ln(10)", "4ln(10)", "8"],
                "answer": "B",
            },
        ],
    },
    {
        "title": "Integration by Logarithms",
        "questions": [
            {
                "prompt": "Find int 5x^4/(x^5+3) dx.",
                "choices": [
                    "5ln|x^5+3| + C",
                    "ln|x^5+3| + C",
                    "(x^5+3)^2/2 + C",
                    "x^5/(x^5+3) + C",
                ],
                "answer": "B",
            },
            {
                "prompt": "Evaluate int_1^e 1/x dx.",
                "choices": ["0", "1", "e - 1", "ln(e - 1)"],
                "answer": "B",
            },
            {
                "prompt": "Find int (2x+3)/(x^2+3x+5) dx.",
                "choices": [
                    "ln|x^2+3x+5| + C",
                    "2ln|x^2+3x+5| + C",
                    "1/(x^2+3x+5) + C",
                    "ln|2x+3| + C",
                ],
                "answer": "A",
            },
            {
                "prompt": "Find int tan(x) dx.",
                "choices": [
                    "ln|cos x| + C",
                    "-ln|cos x| + C",
                    "sec^2 x + C",
                    "-sec x tan x + C",
                ],
                "answer": "B",
            },
        ],
    },
    {
        "title": "Partial Fractions",
        "questions": [
            {
                "prompt": "Find int 5/((x-1)(x+4)) dx.",
                "choices": [
                    "ln|x-1| - ln|x+4| + C",
                    "ln|x+4| - ln|x-1| + C",
                    "5ln|(x-1)(x+4)| + C",
                    "1/(x-1) - 1/(x+4) + C",
                ],
                "answer": "A",
            },
            {
                "prompt": "Which is the correct partial fraction form for 7/((x+2)^2(x-3))?",
                "choices": [
                    "A/(x+2) + B/(x-3)",
                    "A/(x+2)^2 + B/(x-3)^2",
                    "A/(x+2) + B/(x+2)^2 + C/(x-3)",
                    "(Ax+B)/(x+2)^2 + C/(x-3)",
                ],
                "answer": "C",
            },
            {
                "prompt": "Find int 1/(x^2 - 4) dx.",
                "choices": [
                    "(1/2)ln|(x-2)/(x+2)| + C",
                    "(1/4)ln|(x-2)/(x+2)| + C",
                    "ln|x^2-4| + C",
                    "1/(2x) + C",
                ],
                "answer": "B",
            },
            {
                "prompt": "Evaluate int_0^1 3/((x+1)(x+4)) dx.",
                "choices": ["ln(5/8)", "ln(8/5)", "ln(2)", "3ln(4)"],
                "answer": "B",
            },
        ],
    },
    {
        "title": "Improper Integrals",
        "questions": [
            {
                "prompt": "Evaluate int_1^infty 1/x^3 dx.",
                "choices": ["1/2", "1", "2", "Diverges"],
                "answer": "A",
            },
            {
                "prompt": "Evaluate int_0^1 1/sqrt(x) dx.",
                "choices": ["1", "2", "Diverges", "1/2"],
                "answer": "B",
            },
            {
                "prompt": "Determine whether int_1^infty 1/x dx converges.",
                "choices": ["Converges to 0", "Converges to 1", "Converges to infinity", "Diverges"],
                "answer": "D",
            },
            {
                "prompt": "Evaluate int_0^infty e^(-2x) dx.",
                "choices": ["2", "1", "1/2", "Diverges"],
                "answer": "C",
            },
        ],
    },
    {
        "title": "Area Between Two Curves",
        "questions": [
            {
                "prompt": "Find the area between y=x and y=x^2 on 0 <= x <= 1.",
                "choices": ["1/2", "1/3", "1/6", "2/3"],
                "answer": "C",
            },
            {
                "prompt": "Find the area enclosed by y=4-x^2 and y=0.",
                "choices": ["16/3", "32/3", "8", "16"],
                "answer": "B",
            },
            {
                "prompt": "Find the area between y=2x+3 and y=x^2+3.",
                "choices": ["2/3", "4/3", "8/3", "4"],
                "answer": "B",
            },
            {
                "prompt": "Find the area between y=e^x and y=1 on 0 <= x <= ln(3).",
                "choices": ["2 - ln(3)", "3 - ln(3)", "ln(3) - 2", "2 + ln(3)"],
                "answer": "A",
            },
        ],
    },
    {
        "title": "Solids of Revolution: Disks, Washers, and Shells",
        "questions": [
            {
                "prompt": "Rotate the region under y=sqrt(x) from x=0 to x=4 about the x-axis. Find the volume.",
                "choices": ["4pi", "8pi", "16pi", "32pi/3"],
                "answer": "B",
            },
            {
                "prompt": "Rotate the region between y=4 and y=x^2 on 0 <= x <= 2 about the x-axis. Find the volume.",
                "choices": ["64pi/5", "96pi/5", "128pi/5", "32pi"],
                "answer": "C",
            },
            {
                "prompt": "Rotate the region under y=x^2 from x=0 to x=3 about the y-axis using shells. Find the volume.",
                "choices": ["27pi/2", "81pi/4", "81pi/2", "162pi"],
                "answer": "C",
            },
            {
                "prompt": "Rotate the region bounded by x=y^2 and x=4 about the x-axis using shells. Find the volume.",
                "choices": ["4pi", "8pi", "16pi", "32pi/3"],
                "answer": "B",
            },
        ],
    },
    {
        "title": "Separable Differential Equations",
        "questions": [
            {
                "prompt": "Solve dy/dx = 3x^2 y, y(0)=2.",
                "choices": ["y=2e^(x^3)", "y=2x^3+C", "y=e^(3x^2)+1", "y=2e^(3x)"],
                "answer": "A",
            },
            {
                "prompt": "Solve dy/dx = x/y, y(0)=4, with y positive.",
                "choices": ["y=x^2+16", "y=sqrt(x^2+16)", "y=sqrt(2x+16)", "y=4e^(x^2/2)"],
                "answer": "B",
            },
            {
                "prompt": "Find the general solution of dy/dx = 5e^(2x-y).",
                "choices": [
                    "y=(5/2)e^(2x)+C",
                    "y=ln((5/2)e^(2x)+C)",
                    "y=5e^(2x-y)+C",
                    "e^(-y)=5e^(2x)+C",
                ],
                "answer": "B",
            },
            {
                "prompt": "Solve dy/dx = (1+y)/(1+x), y(0)=3.",
                "choices": ["y=4x+3", "y=3x+4", "y=4ln(1+x)", "y=e^(x)+3"],
                "answer": "A",
            },
        ],
    },
    {
        "title": "First-Order Linear Differential Equations",
        "questions": [
            {
                "prompt": "Solve y' + 2y = 6, y(0)=1.",
                "choices": ["y=3-2e^(-2x)", "y=6-5e^(-2x)", "y=1+6x", "y=3+2e^(-2x)"],
                "answer": "A",
            },
            {
                "prompt": "Find the general solution of y' - y = e^x.",
                "choices": ["y=e^x + C", "y=e^x(x+C)", "y=xe^(-x)+C", "y=x+C e^x"],
                "answer": "B",
            },
            {
                "prompt": "Find the general solution of y' + (1/x)y = x for x>0.",
                "choices": ["y=x^2/3 + C/x", "y=x^2 + C", "y=x/2 + C/x", "y=x^3/3 + C"],
                "answer": "A",
            },
            {
                "prompt": "Solve y' + 3y = 12e^x, y(0)=0.",
                "choices": ["y=3e^x - 3e^(-3x)", "y=12e^x + C", "y=3e^x + 3e^(-3x)", "y=e^(3x)-1"],
                "answer": "A",
            },
        ],
    },
    {
        "title": "Geometric Series",
        "questions": [
            {
                "prompt": "Find sum_{n=0}^infty 5(1/3)^n.",
                "choices": ["5/3", "5", "15/2", "15"],
                "answer": "C",
            },
            {
                "prompt": "Find sum_{n=2}^infty 4(1/2)^n.",
                "choices": ["1", "2", "4", "8"],
                "answer": "B",
            },
            {
                "prompt": "Find the sum of 7 - 14/3 + 28/9 - ...",
                "choices": ["21/5", "21", "7/5", "Diverges"],
                "answer": "A",
            },
            {
                "prompt": "For sum_{n=0}^infty ((x-2)^n)/(5^n), find the interval of convergence.",
                "choices": ["[-3,7]", "(-3,7)", "(-infty,infty)", "(2,5)"],
                "answer": "B",
            },
        ],
    },
    {
        "title": "Power Series",
        "questions": [
            {
                "prompt": "Find the interval of convergence of sum_{n=1}^infty (x-2)^n/(n4^n).",
                "choices": ["(-2,6)", "[-2,6)", "(-2,6]", "[-2,6]"],
                "answer": "B",
            },
            {
                "prompt": "Find the radius of convergence of sum_{n=1}^infty n(x+3)^n/7^n.",
                "choices": ["1/7", "3", "7", "infinity"],
                "answer": "C",
            },
            {
                "prompt": "What are the first three nonzero terms of the power series for 1/(1-x) about x=0?",
                "choices": ["1 - x + x^2", "x + x^2 + x^3", "1 + x + x^2", "1 + x/2 + x^2/3"],
                "answer": "C",
            },
            {
                "prompt": "Find the interval of convergence of sum_{n=1}^infty (x-1)^n/n^2.",
                "choices": ["(0,2)", "[0,2]", "[0,2)", "(0,2]"],
                "answer": "B",
            },
        ],
    },
    {
        "title": "Maclaurin Series",
        "questions": [
            {
                "prompt": "Which gives the Maclaurin series for e^(2x) through the x^3 term?",
                "choices": [
                    "1 + 2x + 2x^2 + (4/3)x^3",
                    "1 + 2x + 4x^2 + 8x^3",
                    "2x + 2x^2 + (4/3)x^3",
                    "1 - 2x + 2x^2 - (4/3)x^3",
                ],
                "answer": "A",
            },
            {
                "prompt": "Which gives the Maclaurin series for sin(3x) through the x^5 term?",
                "choices": [
                    "3x - (9/2)x^3 + (81/40)x^5",
                    "3x - 9x^3 + 81x^5",
                    "1 - (9/2)x^2 + (81/24)x^4",
                    "x - x^3/6 + x^5/120",
                ],
                "answer": "A",
            },
            {
                "prompt": "Which is the degree-4 Maclaurin polynomial for cos(x)?",
                "choices": ["1 - x + x^2/2", "1 - x^2/2 + x^4/24", "x - x^3/6", "1 + x^2/2 + x^4/24"],
                "answer": "B",
            },
            {
                "prompt": "Which gives the Maclaurin series for ln(1+x) through the x^4 term?",
                "choices": [
                    "x + x^2/2 + x^3/3 + x^4/4",
                    "1 + x + x^2 + x^3 + x^4",
                    "x - x^2/2 + x^3/3 - x^4/4",
                    "-x - x^2/2 - x^3/3 - x^4/4",
                ],
                "answer": "C",
            },
        ],
    },
    {
        "title": "Functions of Several Variables",
        "questions": [
            {
                "prompt": "Find the domain of f(x,y)=sqrt(9-x^2-y^2).",
                "choices": ["x^2+y^2 < 9", "x^2+y^2 <= 9", "x^2+y^2 >= 9", "All real (x,y)"],
                "answer": "B",
            },
            {
                "prompt": "Evaluate f(x,y)=x^2 y + e^(xy) at (2,0).",
                "choices": ["0", "1", "4", "5"],
                "answer": "B",
            },
            {
                "prompt": "The level curve x^2 + y^2 = 16 is a:",
                "choices": ["Line", "Circle of radius 4", "Parabola", "Circle of radius 16"],
                "answer": "B",
            },
            {
                "prompt": "Find the domain of g(x,y)=ln(x-y)/(x+y).",
                "choices": [
                    "x>y and x+y != 0",
                    "x>=y and x+y != 0",
                    "x<y only",
                    "All real (x,y)",
                ],
                "answer": "A",
            },
        ],
    },
    {
        "title": "Partial Derivatives",
        "questions": [
            {
                "prompt": "If f(x,y)=x^2 y + 3xy^2, find f_x.",
                "choices": ["2xy + 3y^2", "x^2 + 6xy", "2x + 6y", "2xy + 6xy"],
                "answer": "A",
            },
            {
                "prompt": "If f(x,y)=e^(xy), find f_y.",
                "choices": ["y e^(xy)", "x e^(xy)", "e^(xy)", "xy e^(xy)"],
                "answer": "B",
            },
            {
                "prompt": "If f(x,y)=ln(x^2+y^2), find f_x.",
                "choices": ["1/(x^2+y^2)", "2x/(x^2+y^2)", "2y/(x^2+y^2)", "ln(2x)"],
                "answer": "B",
            },
            {
                "prompt": "If f(x,y)=x sin(y) + y cos(x), find f_y.",
                "choices": ["sin(y) - y sin(x)", "x cos(y) + cos(x)", "x cos(y) - sin(x)", "cos(y) + y cos(x)"],
                "answer": "B",
            },
        ],
    },
    {
        "title": "Higher Order Partial Derivatives",
        "questions": [
            {
                "prompt": "If f(x,y)=x^3 y^2, find f_xy.",
                "choices": ["3x^2 y^2", "2x^3 y", "6x^2 y", "6xy^2"],
                "answer": "C",
            },
            {
                "prompt": "If f(x,y)=e^(x+2y), find f_yy.",
                "choices": ["e^(x+2y)", "2e^(x+2y)", "4e^(x+2y)", "0"],
                "answer": "C",
            },
            {
                "prompt": "If f(x,y)=x^2 y + sin(xy), find f_xx.",
                "choices": ["2y - y^2 sin(xy)", "-y^2 sin(xy)", "2x + y cos(xy)", "2y + x^2 sin(xy)"],
                "answer": "A",
            },
            {
                "prompt": "If f(x,y)=ln(x+3y), find f_xy.",
                "choices": ["1/(x+3y)", "-3/(x+3y)^2", "-1/(x+3y)^2", "3/(x+3y)^2"],
                "answer": "B",
            },
        ],
    },
    {
        "title": "Extrema of Functions of Two Variables",
        "questions": [
            {
                "prompt": "Find the critical point and classification for f=x^2+y^2-4x+6y.",
                "choices": ["Local min at (2,-3)", "Local max at (2,-3)", "Saddle at (2,-3)", "Local min at (-2,3)"],
                "answer": "A",
            },
            {
                "prompt": "For f=x^3-3x+y^2-4y, classify the critical point (1,2).",
                "choices": ["Local maximum", "Local minimum", "Saddle point", "Inconclusive"],
                "answer": "B",
            },
            {
                "prompt": "Classify the critical point (0,0) for f=x^2-y^2.",
                "choices": ["Local maximum", "Local minimum", "Saddle point", "No critical point"],
                "answer": "C",
            },
            {
                "prompt": "Find the maximum value of f=-x^2-4y^2+8x+16y.",
                "choices": ["16", "24", "32", "64"],
                "answer": "C",
            },
        ],
    },
    {
        "title": "Extrema Applications",
        "questions": [
            {
                "prompt": "A profit model is P=80x+60y-x^2-2y^2. Which production levels maximize profit?",
                "choices": ["(20,30)", "(40,15)", "(80,60)", "(15,40)"],
                "answer": "B",
            },
            {
                "prompt": "A cost function is C=x^2+xy+y^2-6x-9y+20. Where is cost minimized?",
                "choices": ["(1,4)", "(4,1)", "(3,3)", "(0,0)"],
                "answer": "A",
            },
            {
                "prompt": "Temperature is T=100-2(x-3)^2-(y+1)^2. Where is temperature highest?",
                "choices": ["(0,0)", "(3,-1)", "(-3,1)", "(2,1)"],
                "answer": "B",
            },
            {
                "prompt": "Revenue is R=50x+30y-2x^2-y^2. Which point maximizes revenue?",
                "choices": ["(25,30)", "(10,10)", "(12.5,15)", "(15,12.5)"],
                "answer": "C",
            },
        ],
    },
    {
        "title": "Lagrange Multipliers and Applications",
        "questions": [
            {
                "prompt": "Maximize f=xy subject to x+y=10 with x,y positive. What is the maximum value?",
                "choices": ["10", "20", "25", "100"],
                "answer": "C",
            },
            {
                "prompt": "Maximize f=x+y subject to x^2+y^2=25. What is the maximum value?",
                "choices": ["5", "5sqrt(2)", "10", "25"],
                "answer": "B",
            },
            {
                "prompt": "Maximize P=4x+3y subject to x^2+y^2=25. What is the maximum value?",
                "choices": ["7", "20", "25", "35"],
                "answer": "C",
            },
            {
                "prompt": "Maximize f=e^(xy) subject to x^2+y^2=8. What is the maximum value?",
                "choices": ["e^2", "e^4", "e^8", "1"],
                "answer": "B",
            },
        ],
    },
    {
        "title": "Double Integrals",
        "questions": [
            {
                "prompt": "Evaluate int_0^2 int_0^3 (x+y) dy dx.",
                "choices": ["9", "12", "15", "18"],
                "answer": "C",
            },
            {
                "prompt": "Evaluate the double integral of xy over R=[0,1] x [0,2].",
                "choices": ["1/2", "1", "2", "4"],
                "answer": "B",
            },
            {
                "prompt": "Find the value of int int_R 1 dA where R is 0 <= y <= x <= 2.",
                "choices": ["1", "2", "4", "8"],
                "answer": "B",
            },
            {
                "prompt": "Evaluate int_0^1 int_0^x 2xy dy dx.",
                "choices": ["1/8", "1/4", "1/2", "1"],
                "answer": "B",
            },
        ],
    },
]


def styles():
    base = getSampleStyleSheet()
    base["Title"].alignment = TA_CENTER
    base["Title"].fontSize = 22
    base["Title"].leading = 26
    base["Heading1"].fontSize = 16
    base["Heading1"].leading = 20
    base["Heading2"].fontSize = 12
    base["Heading2"].leading = 14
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
            name="Question",
            parent=base["Normal"],
            fontSize=9.4,
            leading=12,
            spaceBefore=4,
            spaceAfter=2,
        )
    )
    base.add(
        ParagraphStyle(
            name="Choice",
            parent=base["Normal"],
            fontSize=8.7,
            leading=11,
            leftIndent=12,
        )
    )
    base.add(
        ParagraphStyle(
            name="Small",
            parent=base["Normal"],
            fontSize=7.6,
            leading=9,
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

    story.append(Paragraph("Calc 2 Final Study Guide", st["Title"]))
    story.append(Paragraph("80 multiple-choice practice questions, formula cheat sheet, and answer key", st["Subtitle"]))
    story.append(Spacer(1, 0.15 * inch))
    story.append(
        p(
            "Use this as a fast final review. The questions are grouped evenly by your listed topics: four per topic. "
            "The style is inspired by the attached practice exams, but this is an original study guide.",
            st["Normal"],
        )
    )
    story.append(Spacer(1, 0.15 * inch))
    story.append(Paragraph("Cheat Sheet: Concepts and Equations to Memorize", st["Heading1"]))

    for title, bullets in CHEAT_SHEET:
        story.append(Paragraph(title, st["Heading2"]))
        story.append(
            ListFlowable(
                [ListItem(p(bullet, st["Small"]), leftIndent=8) for bullet in bullets],
                bulletType="bullet",
                start="circle",
                leftIndent=14,
            )
        )
        story.append(Spacer(1, 0.05 * inch))

    story.append(PageBreak())
    story.append(Paragraph("Practice Problems", st["Heading1"]))
    story.append(p("Answer each question before checking the key at the end.", st["Normal"]))
    story.append(Spacer(1, 0.1 * inch))

    question_number = 1
    answer_rows = []
    for topic in TOPICS:
        story.append(Paragraph(topic["title"], st["Heading2"]))
        for question in topic["questions"]:
            story.append(p(f"{question_number}. {question['prompt']}", st["Question"]))
            for idx, choice in enumerate(question["choices"]):
                label = chr(ord("A") + idx)
                story.append(p(f"{label}. {choice}", st["Choice"]))
            answer_letter = question["answer"]
            answer_text = question["choices"][ord(answer_letter) - ord("A")]
            answer_rows.append([str(question_number), topic["title"], answer_letter, answer_text])
            question_number += 1
        story.append(Spacer(1, 0.08 * inch))

    story.append(PageBreak())
    story.append(Paragraph("Blank Answer Sheet", st["Heading1"]))
    story.append(p("Circle or mark one choice for each question, then compare with the key.", st["Normal"]))
    story.append(Spacer(1, 0.1 * inch))
    blank_data = []
    for start in range(1, 81, 4):
        row = []
        for n in range(start, min(start + 4, 81)):
            row.extend([str(n), "A  B  C  D"])
        blank_data.append(row)
    blank_table = Table(blank_data, colWidths=[0.32 * inch, 1.22 * inch] * 4, repeatRows=0)
    blank_table.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#bbbbbb")),
                ("FONT", (0, 0), (-1, -1), "Helvetica", 8),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#fbfbfb")),
            ]
        )
    )
    story.append(blank_table)

    story.append(PageBreak())
    story.append(Paragraph("Answer Key", st["Heading1"]))
    key_data = [["#", "Topic", "Ans", "Correct answer"]] + answer_rows
    key_table = Table(key_data, colWidths=[0.35 * inch, 2.0 * inch, 0.35 * inch, 4.0 * inch], repeatRows=1)
    key_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#222222")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONT", (0, 0), (-1, 0), "Helvetica-Bold", 7.4),
                ("FONT", (0, 1), (-1, -1), "Helvetica", 6.8),
                ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#cccccc")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f7f7f7")]),
            ]
        )
    )
    story.append(key_table)

    doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)


def write_markdown() -> None:
    lines = [
        "# Calc 2 Final Study Guide",
        "",
        "80 multiple-choice practice questions, formula cheat sheet, and answer key.",
        "",
        "## Cheat Sheet: Concepts and Equations to Memorize",
        "",
    ]
    for title, bullets in CHEAT_SHEET:
        lines.append(f"### {title}")
        for bullet in bullets:
            lines.append(f"- {bullet}")
        lines.append("")

    lines.append("## Practice Problems")
    lines.append("")
    question_number = 1
    answer_rows = []
    for topic in TOPICS:
        lines.append(f"### {topic['title']}")
        lines.append("")
        for question in topic["questions"]:
            lines.append(f"{question_number}. {question['prompt']}")
            for idx, choice in enumerate(question["choices"]):
                label = chr(ord("A") + idx)
                lines.append(f"   {label}. {choice}")
            answer_letter = question["answer"]
            answer_text = question["choices"][ord(answer_letter) - ord("A")]
            answer_rows.append((question_number, topic["title"], answer_letter, answer_text))
            lines.append("")
            question_number += 1

    lines.append("## Blank Answer Sheet")
    lines.append("")
    for start in range(1, 81, 4):
        chunk = []
        for n in range(start, min(start + 4, 81)):
            chunk.append(f"{n}. A B C D")
        lines.append(" | ".join(chunk))
    lines.append("")
    lines.append("## Answer Key")
    lines.append("")
    lines.append("| # | Topic | Answer | Correct answer |")
    lines.append("|---|---|---|---|")
    for number, topic, answer, answer_text in answer_rows:
        lines.append(f"| {number} | {topic} | {answer} | {answer_text} |")
    lines.append("")

    OUTPUT_MD.write_text("\n".join(lines), encoding="utf-8")


def validate_content() -> None:
    question_count = sum(len(topic["questions"]) for topic in TOPICS)
    topic_count = len(TOPICS)
    if topic_count != 20:
        raise ValueError(f"Expected 20 topics, found {topic_count}")
    if question_count != 80:
        raise ValueError(f"Expected 80 questions, found {question_count}")
    for topic in TOPICS:
        if len(topic["questions"]) != 4:
            raise ValueError(f"Topic {topic['title']} does not have 4 questions")
        for question in topic["questions"]:
            if question["answer"] not in {"A", "B", "C", "D"}:
                raise ValueError(f"Invalid answer in {topic['title']}: {question['answer']}")
            if len(question["choices"]) != 4:
                raise ValueError(f"Question in {topic['title']} does not have 4 choices")


if __name__ == "__main__":
    validate_content()
    write_markdown()
    build_pdf()
    print(f"Wrote {OUTPUT_PDF} and {OUTPUT_MD}")
