# Calc 2 Final Study Guide

80 multiple-choice practice questions, formula cheat sheet, and answer key.

## Cheat Sheet: Concepts and Equations to Memorize

### 1. Basic integration
- Power rule: int x^n dx = x^(n+1)/(n+1) + C for n != -1.
- Log rule: int 1/x dx = ln|x| + C.
- Exponential rules: int e^(kx) dx = e^(kx)/k + C; int a^x dx = a^x/ln(a) + C.
- Definite integrals use F(b)-F(a). Keep constants only for indefinite integrals.

### 2. Integration by parts
- Formula: int u dv = uv - int v du.
- Choose u with LIATE: Log, Inverse trig, Algebraic, Trig, Exponential.
- Common setup: int x e^x dx uses u=x and dv=e^x dx.
- For int ln(x) dx, use u=ln(x), dv=dx.

### 3. Substitution, average value, and applications
- u-substitution reverses the Chain Rule: choose u as the inside expression and replace du.
- Average value on [a,b]: f_avg = (1/(b-a)) int_a^b f(x) dx.
- Net change/displacement: int_a^b rate(t) dt.
- If bounds are in x, change them to u-bounds or convert back to x before evaluating.

### 4. Integration by logarithms
- Log-form integrals: int f'(x)/f(x) dx = ln|f(x)| + C.
- int tan x dx = -ln|cos x| + C = ln|sec x| + C.
- int cot x dx = ln|sin x| + C.
- Always use absolute value inside ln for antiderivatives when the input can be negative.

### 5. Partial fractions
- Partial fractions require factoring the denominator first.
- Repeated linear factor (x-a)^k gives A1/(x-a) + A2/(x-a)^2 + ... + Ak/(x-a)^k.
- Irreducible quadratic ax^2+bx+c gives (Ax+B)/(ax^2+bx+c).
- After decomposing, integrate terms like A/(x-a) as A ln|x-a|.

### 6. Improper integrals
- Infinite interval: int_a^infty f(x) dx = lim_{b->infty} int_a^b f(x) dx.
- Vertical asymptote at a: int_a^b f(x) dx = lim_{t->a+} int_t^b f(x) dx.
- p-test: int_1^infty 1/x^p dx converges if p > 1 and diverges if p <= 1.
- Near zero: int_0^1 1/x^p dx converges if p < 1 and diverges if p >= 1.

### 7. Area between two curves
- Area between curves: int_a^b (top - bottom) dx, or int_c^d (right - left) dy.
- Find intersections first unless the interval is already given.
- If top/bottom switches, split the integral at the crossing point.
- Area is nonnegative; use absolute difference if needed.

### 8. Solids of revolution
- Disks/washers about a horizontal or vertical axis: V = pi int (R^2 - r^2) d(variable).
- Shells: V = 2pi int (radius)(height) d(variable). Shells are parallel to the axis of rotation.
- Radius is distance to the axis of rotation; height is top-bottom or right-left.
- Sketch first; intersections usually become bounds.

### 9. Separable differential equations
- Separable DE: dy/dx = g(x)h(y). Move y terms with dy and x terms with dx, then integrate.
- Example pattern: dy/dx = ky gives y = Ce^(kx).
- Do not forget the constant of integration before applying an initial condition.
- If y appears in a denominator, note any lost constant/equilibrium solutions.

### 10. First-order linear differential equations
- First-order linear form: y' + p(x)y = q(x).
- Integrating factor: mu(x) = e^(int p(x) dx). Then (mu y)' = mu q(x).
- Solution form: y = (int mu(x)q(x) dx + C)/mu(x).
- Use initial conditions after finding the general solution.

### 11. Geometric series
- Geometric series: sum_{n=0}^infty ar^n = a/(1-r), converges when |r| < 1.
- If a series starts at n=k, identify the first term a_k and use a_k/(1-r).
- If |r| >= 1, the infinite geometric series diverges.
- For sum ((x-c)/R)^n, convergence is usually |x-c| < R before endpoint checks.

### 12. Power series
- Use the ratio test to find radius R; always test endpoints separately.
- Interval of convergence is centered at c for powers (x-c)^n.
- At endpoints, substitute the endpoint into the original series, then test that number series.
- Common tests at endpoints: p-series, alternating series, and geometric series.

### 13. Maclaurin series
- Maclaurin series: e^x = sum x^n/n!, sin x = x - x^3/3! + x^5/5! - ..., cos x = 1 - x^2/2! + x^4/4! - ...
- ln(1+x) = x - x^2/2 + x^3/3 - x^4/4 + ... for -1 < x <= 1.
- 1/(1-x) = 1 + x + x^2 + x^3 + ... for |x| < 1.
- Substitute carefully: e^(2x), sin(3x), and ln(1+2x) replace x in the known series.

### 14. Functions of several variables
- Domain checks: square roots need inside >= 0; logs need inside > 0; denominators cannot be 0.
- Level curves set f(x,y)=constant and describe traces in the xy-plane.
- For z=f(x,y), plug in the ordered pair exactly as written.
- Boundary restrictions can combine, such as log input > 0 and denominator != 0.

### 15. Partial derivatives
- Partial derivative f_x treats y as constant; f_y treats x as constant.
- Use the same product, quotient, and chain rules from single-variable calculus.
- For e^(xy), f_x = y e^(xy) and f_y = x e^(xy).
- For ln(g(x,y)), f_x = g_x/g and f_y = g_y/g.

### 16. Higher order partial derivatives
- Higher partials: f_xy means differentiate first with respect to x, then y.
- If second partials are continuous, f_xy = f_yx.
- Second derivative test uses f_xx, f_yy, and f_xy at a critical point.
- Keep track of which variable is constant at each differentiation step.

### 17. Extrema of functions of two variables
- Critical points solve f_x = 0 and f_y = 0.
- Second derivative test: D = f_xx f_yy - (f_xy)^2. If D>0 and f_xx>0, local min; if D>0 and f_xx<0, local max; if D<0, saddle.
- If D=0, the test is inconclusive.
- Quadratic functions often have extrema at their vertex/critical point.

### 18. Extrema applications
- Translate the story into an objective function, then set partial derivatives equal to zero.
- Check whether the model is concave down for a maximum or concave up for a minimum.
- For independent variables, solve f_x=0 and f_y=0 simultaneously.
- Use units carefully: many business problems use thousands of units or dollars.

### 19. Lagrange multipliers and applications
- For constrained extrema, solve grad f = lambda grad g plus the constraint g(x,y)=0.
- For linear objective c dot x on a circle/sphere, the maximum occurs in the direction of c.
- For x+y fixed, products like xy are maximized when x=y.
- After finding candidate points, plug them into f and choose the requested max/min value.

### 20. Double integrals
- Over rectangles: int_a^b int_c^d f(x,y) dy dx; integrate inside first.
- Over type I regions: a <= x <= b and g1(x) <= y <= g2(x).
- Over type II regions: c <= y <= d and h1(y) <= x <= h2(y).
- A double integral of 1 over a region gives its area.

## Practice Problems

### Basic Integration

1. Evaluate int_0^2 (3x^2 - 4x + 5) dx.
   A. 8
   B. 10
   C. 12
   D. 14

2. Find int (6e^(2x) - 4/x) dx.
   A. 6e^(2x) - 4ln|x| + C
   B. 12e^(2x) - 4ln|x| + C
   C. 3e^(2x) - 4ln|x| + C
   D. 3e^(2x) - 4/x^2 + C

3. If v(t)=12t^2 - 6t and s(0)=4, find s(t).
   A. 4t^3 - 3t^2 + 4
   B. 12t^3 - 6t^2 + 4
   C. 4t^3 - 6t^2 + 4
   D. 24t - 6

4. Evaluate int_1^4 x^(-1/2) dx.
   A. 1
   B. 3/2
   C. 4
   D. 2

### Integration by Parts

5. Find int x e^x dx.
   A. xe^x + e^x + C
   B. e^x(x - 1) + C
   C. x^2 e^x/2 + C
   D. e^x/(x - 1) + C

6. Evaluate int_0^1 x ln(x) dx.
   A. -1/4
   B. 1/4
   C. -1/2
   D. 0

7. Evaluate int_0^(pi/2) x cos(x) dx.
   A. pi/2 + 1
   B. 1 - pi/2
   C. pi/2 - 1
   D. pi/4

8. Find int ln(x) dx for x>0.
   A. ln(x)/x + C
   B. x ln(x) - x + C
   C. x ln(x) + x + C
   D. 1/x + C

### Integration by Substitution, Average Value, and Applications

9. Evaluate int_0^1 2x sqrt(x^2 + 1) dx.
   A. (2/3)(2sqrt(2) - 1)
   B. sqrt(2) - 1
   C. (1/3)(2sqrt(2) - 1)
   D. 2sqrt(2)

10. Find the average value of f(x)=3x^2+1 on [0,2].
   A. 3
   B. 4
   C. 5
   D. 6

11. Find int x/(x^2+4)^3 dx.
   A. -1/(4(x^2+4)^2) + C
   B. 1/(2(x^2+4)^2) + C
   C. -1/(2(x^2+4)) + C
   D. ln(x^2+4)/2 + C

12. A particle has velocity v(t)=4t/(t^2+1). What is its displacement from t=0 to t=3?
   A. ln(10)
   B. 2ln(10)
   C. 4ln(10)
   D. 8

### Integration by Logarithms

13. Find int 5x^4/(x^5+3) dx.
   A. 5ln|x^5+3| + C
   B. ln|x^5+3| + C
   C. (x^5+3)^2/2 + C
   D. x^5/(x^5+3) + C

14. Evaluate int_1^e 1/x dx.
   A. 0
   B. 1
   C. e - 1
   D. ln(e - 1)

15. Find int (2x+3)/(x^2+3x+5) dx.
   A. ln|x^2+3x+5| + C
   B. 2ln|x^2+3x+5| + C
   C. 1/(x^2+3x+5) + C
   D. ln|2x+3| + C

16. Find int tan(x) dx.
   A. ln|cos x| + C
   B. -ln|cos x| + C
   C. sec^2 x + C
   D. -sec x tan x + C

### Partial Fractions

17. Find int 5/((x-1)(x+4)) dx.
   A. ln|x-1| - ln|x+4| + C
   B. ln|x+4| - ln|x-1| + C
   C. 5ln|(x-1)(x+4)| + C
   D. 1/(x-1) - 1/(x+4) + C

18. Which is the correct partial fraction form for 7/((x+2)^2(x-3))?
   A. A/(x+2) + B/(x-3)
   B. A/(x+2)^2 + B/(x-3)^2
   C. A/(x+2) + B/(x+2)^2 + C/(x-3)
   D. (Ax+B)/(x+2)^2 + C/(x-3)

19. Find int 1/(x^2 - 4) dx.
   A. (1/2)ln|(x-2)/(x+2)| + C
   B. (1/4)ln|(x-2)/(x+2)| + C
   C. ln|x^2-4| + C
   D. 1/(2x) + C

20. Evaluate int_0^1 3/((x+1)(x+4)) dx.
   A. ln(5/8)
   B. ln(8/5)
   C. ln(2)
   D. 3ln(4)

### Improper Integrals

21. Evaluate int_1^infty 1/x^3 dx.
   A. 1/2
   B. 1
   C. 2
   D. Diverges

22. Evaluate int_0^1 1/sqrt(x) dx.
   A. 1
   B. 2
   C. Diverges
   D. 1/2

23. Determine whether int_1^infty 1/x dx converges.
   A. Converges to 0
   B. Converges to 1
   C. Converges to infinity
   D. Diverges

24. Evaluate int_0^infty e^(-2x) dx.
   A. 2
   B. 1
   C. 1/2
   D. Diverges

### Area Between Two Curves

25. Find the area between y=x and y=x^2 on 0 <= x <= 1.
   A. 1/2
   B. 1/3
   C. 1/6
   D. 2/3

26. Find the area enclosed by y=4-x^2 and y=0.
   A. 16/3
   B. 32/3
   C. 8
   D. 16

27. Find the area between y=2x+3 and y=x^2+3.
   A. 2/3
   B. 4/3
   C. 8/3
   D. 4

28. Find the area between y=e^x and y=1 on 0 <= x <= ln(3).
   A. 2 - ln(3)
   B. 3 - ln(3)
   C. ln(3) - 2
   D. 2 + ln(3)

### Solids of Revolution: Disks, Washers, and Shells

29. Rotate the region under y=sqrt(x) from x=0 to x=4 about the x-axis. Find the volume.
   A. 4pi
   B. 8pi
   C. 16pi
   D. 32pi/3

30. Rotate the region between y=4 and y=x^2 on 0 <= x <= 2 about the x-axis. Find the volume.
   A. 64pi/5
   B. 96pi/5
   C. 128pi/5
   D. 32pi

31. Rotate the region under y=x^2 from x=0 to x=3 about the y-axis using shells. Find the volume.
   A. 27pi/2
   B. 81pi/4
   C. 81pi/2
   D. 162pi

32. Rotate the region bounded by x=y^2 and x=4 about the x-axis using shells. Find the volume.
   A. 4pi
   B. 8pi
   C. 16pi
   D. 32pi/3

### Separable Differential Equations

33. Solve dy/dx = 3x^2 y, y(0)=2.
   A. y=2e^(x^3)
   B. y=2x^3+C
   C. y=e^(3x^2)+1
   D. y=2e^(3x)

34. Solve dy/dx = x/y, y(0)=4, with y positive.
   A. y=x^2+16
   B. y=sqrt(x^2+16)
   C. y=sqrt(2x+16)
   D. y=4e^(x^2/2)

35. Find the general solution of dy/dx = 5e^(2x-y).
   A. y=(5/2)e^(2x)+C
   B. y=ln((5/2)e^(2x)+C)
   C. y=5e^(2x-y)+C
   D. e^(-y)=5e^(2x)+C

36. Solve dy/dx = (1+y)/(1+x), y(0)=3.
   A. y=4x+3
   B. y=3x+4
   C. y=4ln(1+x)
   D. y=e^(x)+3

### First-Order Linear Differential Equations

37. Solve y' + 2y = 6, y(0)=1.
   A. y=3-2e^(-2x)
   B. y=6-5e^(-2x)
   C. y=1+6x
   D. y=3+2e^(-2x)

38. Find the general solution of y' - y = e^x.
   A. y=e^x + C
   B. y=e^x(x+C)
   C. y=xe^(-x)+C
   D. y=x+C e^x

39. Find the general solution of y' + (1/x)y = x for x>0.
   A. y=x^2/3 + C/x
   B. y=x^2 + C
   C. y=x/2 + C/x
   D. y=x^3/3 + C

40. Solve y' + 3y = 12e^x, y(0)=0.
   A. y=3e^x - 3e^(-3x)
   B. y=12e^x + C
   C. y=3e^x + 3e^(-3x)
   D. y=e^(3x)-1

### Geometric Series

41. Find sum_{n=0}^infty 5(1/3)^n.
   A. 5/3
   B. 5
   C. 15/2
   D. 15

42. Find sum_{n=2}^infty 4(1/2)^n.
   A. 1
   B. 2
   C. 4
   D. 8

43. Find the sum of 7 - 14/3 + 28/9 - ...
   A. 21/5
   B. 21
   C. 7/5
   D. Diverges

44. For sum_{n=0}^infty ((x-2)^n)/(5^n), find the interval of convergence.
   A. [-3,7]
   B. (-3,7)
   C. (-infty,infty)
   D. (2,5)

### Power Series

45. Find the interval of convergence of sum_{n=1}^infty (x-2)^n/(n4^n).
   A. (-2,6)
   B. [-2,6)
   C. (-2,6]
   D. [-2,6]

46. Find the radius of convergence of sum_{n=1}^infty n(x+3)^n/7^n.
   A. 1/7
   B. 3
   C. 7
   D. infinity

47. What are the first three nonzero terms of the power series for 1/(1-x) about x=0?
   A. 1 - x + x^2
   B. x + x^2 + x^3
   C. 1 + x + x^2
   D. 1 + x/2 + x^2/3

48. Find the interval of convergence of sum_{n=1}^infty (x-1)^n/n^2.
   A. (0,2)
   B. [0,2]
   C. [0,2)
   D. (0,2]

### Maclaurin Series

49. Which gives the Maclaurin series for e^(2x) through the x^3 term?
   A. 1 + 2x + 2x^2 + (4/3)x^3
   B. 1 + 2x + 4x^2 + 8x^3
   C. 2x + 2x^2 + (4/3)x^3
   D. 1 - 2x + 2x^2 - (4/3)x^3

50. Which gives the Maclaurin series for sin(3x) through the x^5 term?
   A. 3x - (9/2)x^3 + (81/40)x^5
   B. 3x - 9x^3 + 81x^5
   C. 1 - (9/2)x^2 + (81/24)x^4
   D. x - x^3/6 + x^5/120

51. Which is the degree-4 Maclaurin polynomial for cos(x)?
   A. 1 - x + x^2/2
   B. 1 - x^2/2 + x^4/24
   C. x - x^3/6
   D. 1 + x^2/2 + x^4/24

52. Which gives the Maclaurin series for ln(1+x) through the x^4 term?
   A. x + x^2/2 + x^3/3 + x^4/4
   B. 1 + x + x^2 + x^3 + x^4
   C. x - x^2/2 + x^3/3 - x^4/4
   D. -x - x^2/2 - x^3/3 - x^4/4

### Functions of Several Variables

53. Find the domain of f(x,y)=sqrt(9-x^2-y^2).
   A. x^2+y^2 < 9
   B. x^2+y^2 <= 9
   C. x^2+y^2 >= 9
   D. All real (x,y)

54. Evaluate f(x,y)=x^2 y + e^(xy) at (2,0).
   A. 0
   B. 1
   C. 4
   D. 5

55. The level curve x^2 + y^2 = 16 is a:
   A. Line
   B. Circle of radius 4
   C. Parabola
   D. Circle of radius 16

56. Find the domain of g(x,y)=ln(x-y)/(x+y).
   A. x>y and x+y != 0
   B. x>=y and x+y != 0
   C. x<y only
   D. All real (x,y)

### Partial Derivatives

57. If f(x,y)=x^2 y + 3xy^2, find f_x.
   A. 2xy + 3y^2
   B. x^2 + 6xy
   C. 2x + 6y
   D. 2xy + 6xy

58. If f(x,y)=e^(xy), find f_y.
   A. y e^(xy)
   B. x e^(xy)
   C. e^(xy)
   D. xy e^(xy)

59. If f(x,y)=ln(x^2+y^2), find f_x.
   A. 1/(x^2+y^2)
   B. 2x/(x^2+y^2)
   C. 2y/(x^2+y^2)
   D. ln(2x)

60. If f(x,y)=x sin(y) + y cos(x), find f_y.
   A. sin(y) - y sin(x)
   B. x cos(y) + cos(x)
   C. x cos(y) - sin(x)
   D. cos(y) + y cos(x)

### Higher Order Partial Derivatives

61. If f(x,y)=x^3 y^2, find f_xy.
   A. 3x^2 y^2
   B. 2x^3 y
   C. 6x^2 y
   D. 6xy^2

62. If f(x,y)=e^(x+2y), find f_yy.
   A. e^(x+2y)
   B. 2e^(x+2y)
   C. 4e^(x+2y)
   D. 0

63. If f(x,y)=x^2 y + sin(xy), find f_xx.
   A. 2y - y^2 sin(xy)
   B. -y^2 sin(xy)
   C. 2x + y cos(xy)
   D. 2y + x^2 sin(xy)

64. If f(x,y)=ln(x+3y), find f_xy.
   A. 1/(x+3y)
   B. -3/(x+3y)^2
   C. -1/(x+3y)^2
   D. 3/(x+3y)^2

### Extrema of Functions of Two Variables

65. Find the critical point and classification for f=x^2+y^2-4x+6y.
   A. Local min at (2,-3)
   B. Local max at (2,-3)
   C. Saddle at (2,-3)
   D. Local min at (-2,3)

66. For f=x^3-3x+y^2-4y, classify the critical point (1,2).
   A. Local maximum
   B. Local minimum
   C. Saddle point
   D. Inconclusive

67. Classify the critical point (0,0) for f=x^2-y^2.
   A. Local maximum
   B. Local minimum
   C. Saddle point
   D. No critical point

68. Find the maximum value of f=-x^2-4y^2+8x+16y.
   A. 16
   B. 24
   C. 32
   D. 64

### Extrema Applications

69. A profit model is P=80x+60y-x^2-2y^2. Which production levels maximize profit?
   A. (20,30)
   B. (40,15)
   C. (80,60)
   D. (15,40)

70. A cost function is C=x^2+xy+y^2-6x-9y+20. Where is cost minimized?
   A. (1,4)
   B. (4,1)
   C. (3,3)
   D. (0,0)

71. Temperature is T=100-2(x-3)^2-(y+1)^2. Where is temperature highest?
   A. (0,0)
   B. (3,-1)
   C. (-3,1)
   D. (2,1)

72. Revenue is R=50x+30y-2x^2-y^2. Which point maximizes revenue?
   A. (25,30)
   B. (10,10)
   C. (12.5,15)
   D. (15,12.5)

### Lagrange Multipliers and Applications

73. Maximize f=xy subject to x+y=10 with x,y positive. What is the maximum value?
   A. 10
   B. 20
   C. 25
   D. 100

74. Maximize f=x+y subject to x^2+y^2=25. What is the maximum value?
   A. 5
   B. 5sqrt(2)
   C. 10
   D. 25

75. Maximize P=4x+3y subject to x^2+y^2=25. What is the maximum value?
   A. 7
   B. 20
   C. 25
   D. 35

76. Maximize f=e^(xy) subject to x^2+y^2=8. What is the maximum value?
   A. e^2
   B. e^4
   C. e^8
   D. 1

### Double Integrals

77. Evaluate int_0^2 int_0^3 (x+y) dy dx.
   A. 9
   B. 12
   C. 15
   D. 18

78. Evaluate the double integral of xy over R=[0,1] x [0,2].
   A. 1/2
   B. 1
   C. 2
   D. 4

79. Find the value of int int_R 1 dA where R is 0 <= y <= x <= 2.
   A. 1
   B. 2
   C. 4
   D. 8

80. Evaluate int_0^1 int_0^x 2xy dy dx.
   A. 1/8
   B. 1/4
   C. 1/2
   D. 1

## Blank Answer Sheet

1. A B C D | 2. A B C D | 3. A B C D | 4. A B C D
5. A B C D | 6. A B C D | 7. A B C D | 8. A B C D
9. A B C D | 10. A B C D | 11. A B C D | 12. A B C D
13. A B C D | 14. A B C D | 15. A B C D | 16. A B C D
17. A B C D | 18. A B C D | 19. A B C D | 20. A B C D
21. A B C D | 22. A B C D | 23. A B C D | 24. A B C D
25. A B C D | 26. A B C D | 27. A B C D | 28. A B C D
29. A B C D | 30. A B C D | 31. A B C D | 32. A B C D
33. A B C D | 34. A B C D | 35. A B C D | 36. A B C D
37. A B C D | 38. A B C D | 39. A B C D | 40. A B C D
41. A B C D | 42. A B C D | 43. A B C D | 44. A B C D
45. A B C D | 46. A B C D | 47. A B C D | 48. A B C D
49. A B C D | 50. A B C D | 51. A B C D | 52. A B C D
53. A B C D | 54. A B C D | 55. A B C D | 56. A B C D
57. A B C D | 58. A B C D | 59. A B C D | 60. A B C D
61. A B C D | 62. A B C D | 63. A B C D | 64. A B C D
65. A B C D | 66. A B C D | 67. A B C D | 68. A B C D
69. A B C D | 70. A B C D | 71. A B C D | 72. A B C D
73. A B C D | 74. A B C D | 75. A B C D | 76. A B C D
77. A B C D | 78. A B C D | 79. A B C D | 80. A B C D

## Answer Key

| # | Topic | Answer | Correct answer |
|---|---|---|---|
| 1 | Basic Integration | B | 10 |
| 2 | Basic Integration | C | 3e^(2x) - 4ln|x| + C |
| 3 | Basic Integration | A | 4t^3 - 3t^2 + 4 |
| 4 | Basic Integration | D | 2 |
| 5 | Integration by Parts | B | e^x(x - 1) + C |
| 6 | Integration by Parts | A | -1/4 |
| 7 | Integration by Parts | C | pi/2 - 1 |
| 8 | Integration by Parts | B | x ln(x) - x + C |
| 9 | Integration by Substitution, Average Value, and Applications | A | (2/3)(2sqrt(2) - 1) |
| 10 | Integration by Substitution, Average Value, and Applications | C | 5 |
| 11 | Integration by Substitution, Average Value, and Applications | A | -1/(4(x^2+4)^2) + C |
| 12 | Integration by Substitution, Average Value, and Applications | B | 2ln(10) |
| 13 | Integration by Logarithms | B | ln|x^5+3| + C |
| 14 | Integration by Logarithms | B | 1 |
| 15 | Integration by Logarithms | A | ln|x^2+3x+5| + C |
| 16 | Integration by Logarithms | B | -ln|cos x| + C |
| 17 | Partial Fractions | A | ln|x-1| - ln|x+4| + C |
| 18 | Partial Fractions | C | A/(x+2) + B/(x+2)^2 + C/(x-3) |
| 19 | Partial Fractions | B | (1/4)ln|(x-2)/(x+2)| + C |
| 20 | Partial Fractions | B | ln(8/5) |
| 21 | Improper Integrals | A | 1/2 |
| 22 | Improper Integrals | B | 2 |
| 23 | Improper Integrals | D | Diverges |
| 24 | Improper Integrals | C | 1/2 |
| 25 | Area Between Two Curves | C | 1/6 |
| 26 | Area Between Two Curves | B | 32/3 |
| 27 | Area Between Two Curves | B | 4/3 |
| 28 | Area Between Two Curves | A | 2 - ln(3) |
| 29 | Solids of Revolution: Disks, Washers, and Shells | B | 8pi |
| 30 | Solids of Revolution: Disks, Washers, and Shells | C | 128pi/5 |
| 31 | Solids of Revolution: Disks, Washers, and Shells | C | 81pi/2 |
| 32 | Solids of Revolution: Disks, Washers, and Shells | B | 8pi |
| 33 | Separable Differential Equations | A | y=2e^(x^3) |
| 34 | Separable Differential Equations | B | y=sqrt(x^2+16) |
| 35 | Separable Differential Equations | B | y=ln((5/2)e^(2x)+C) |
| 36 | Separable Differential Equations | A | y=4x+3 |
| 37 | First-Order Linear Differential Equations | A | y=3-2e^(-2x) |
| 38 | First-Order Linear Differential Equations | B | y=e^x(x+C) |
| 39 | First-Order Linear Differential Equations | A | y=x^2/3 + C/x |
| 40 | First-Order Linear Differential Equations | A | y=3e^x - 3e^(-3x) |
| 41 | Geometric Series | C | 15/2 |
| 42 | Geometric Series | B | 2 |
| 43 | Geometric Series | A | 21/5 |
| 44 | Geometric Series | B | (-3,7) |
| 45 | Power Series | B | [-2,6) |
| 46 | Power Series | C | 7 |
| 47 | Power Series | C | 1 + x + x^2 |
| 48 | Power Series | B | [0,2] |
| 49 | Maclaurin Series | A | 1 + 2x + 2x^2 + (4/3)x^3 |
| 50 | Maclaurin Series | A | 3x - (9/2)x^3 + (81/40)x^5 |
| 51 | Maclaurin Series | B | 1 - x^2/2 + x^4/24 |
| 52 | Maclaurin Series | C | x - x^2/2 + x^3/3 - x^4/4 |
| 53 | Functions of Several Variables | B | x^2+y^2 <= 9 |
| 54 | Functions of Several Variables | B | 1 |
| 55 | Functions of Several Variables | B | Circle of radius 4 |
| 56 | Functions of Several Variables | A | x>y and x+y != 0 |
| 57 | Partial Derivatives | A | 2xy + 3y^2 |
| 58 | Partial Derivatives | B | x e^(xy) |
| 59 | Partial Derivatives | B | 2x/(x^2+y^2) |
| 60 | Partial Derivatives | B | x cos(y) + cos(x) |
| 61 | Higher Order Partial Derivatives | C | 6x^2 y |
| 62 | Higher Order Partial Derivatives | C | 4e^(x+2y) |
| 63 | Higher Order Partial Derivatives | A | 2y - y^2 sin(xy) |
| 64 | Higher Order Partial Derivatives | B | -3/(x+3y)^2 |
| 65 | Extrema of Functions of Two Variables | A | Local min at (2,-3) |
| 66 | Extrema of Functions of Two Variables | B | Local minimum |
| 67 | Extrema of Functions of Two Variables | C | Saddle point |
| 68 | Extrema of Functions of Two Variables | C | 32 |
| 69 | Extrema Applications | B | (40,15) |
| 70 | Extrema Applications | A | (1,4) |
| 71 | Extrema Applications | B | (3,-1) |
| 72 | Extrema Applications | C | (12.5,15) |
| 73 | Lagrange Multipliers and Applications | C | 25 |
| 74 | Lagrange Multipliers and Applications | B | 5sqrt(2) |
| 75 | Lagrange Multipliers and Applications | C | 25 |
| 76 | Lagrange Multipliers and Applications | B | e^4 |
| 77 | Double Integrals | C | 15 |
| 78 | Double Integrals | B | 1 |
| 79 | Double Integrals | B | 2 |
| 80 | Double Integrals | B | 1/4 |
