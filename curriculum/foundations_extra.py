"""Additional original lesson content, kept separate from rendering."""
CONTENTS = {
"linear-equations": {
"motivation":"Equations express constraints. Solving them finds inputs that satisfy a relationship.",
"intuition":"Maintain equality by applying the same operation to both sides.",
"formula":r"ax+b=c\quad\Longrightarrow\quad x=\frac{c-b}{a}\qquad(a\ne0)",
"meaning":"Here a and b are fixed coefficients, c is the target, and x is the unknown. Subtract b, then divide by nonzero a.",
"examples":["Beginner: x+2=5 gives x=3.","Intermediate: 2x+3=11 gives 2x=8, hence x=4.","Applied: if a simple pricing model is cost=2×units+3, a target cost of 11 corresponds to 4 units."],
"misconception":"If a=0, division is invalid: the equation either holds for every x or has no solution.",
"question":"Solve 2x + 3 = 11.","options":["4","7","5"],"feedback":"Subtract 3 to obtain 2x=8; divide by 2 to get x=4.",
"code":"a, b, c = 2, 3, 11\nx = (c - b) / a\nprint(x)  # 4.0","lab":"linear-equation",
"reference":("MIT 18.01: Single Variable Calculus", "https://ocw.mit.edu/courses/18-01-single-variable-calculus-fall-2006/")},
"integrals": {
"motivation":"An integral accumulates a changing quantity, such as total energy from a varying rate of power.",
"intuition":"Approximate the area under a curve by many narrow rectangles. As their widths shrink, the sums approach a definite integral when the function is integrable.",
"formula":r"\int_0^b x\,dx=\left[\frac{x^2}{2}\right]_0^b=\frac{b^2}{2}",
"meaning":"x is the input, dx indicates the integration variable, and b≥0 is the upper bound in this example. The integral is signed accumulation.",
"examples":["Beginner: ∫₀¹ x dx = 1/2.","Intermediate: ∫₀² x dx = 2²/2 = 2.","Applied: if power rises linearly from 0 to 2 kW over 2 hours, its idealized energy is 2 kWh."],
"misconception":"A definite integral is signed: contributions below the horizontal axis count negatively, so it need not equal geometric area.",
"question":"What is ∫₀² x dx?","options":["2","4","1"],"feedback":"Use x²/2 at the bounds: 2²/2 − 0 = 2.",
"code":"def integral_of_x(b):\n    return b*b/2\n\nprint(integral_of_x(2))  # 2.0","lab":"integral",
"reference":("MIT 18.01: Single Variable Calculus", "https://ocw.mit.edu/courses/18-01-single-variable-calculus-fall-2006/")},
"finite-differences": {
"motivation":"Sometimes a function can be evaluated but its derivative is difficult to obtain analytically.",
"intuition":"Estimate the slope by comparing function values on either side of the point.",
"formula":r"f'(x)\approx\frac{f(x+h)-f(x-h)}{2h}\qquad(h>0)",
"meaning":"The approximation is a central difference. For sufficiently smooth functions its truncation error is proportional to h²; floating-point cancellation can dominate when h is too small.",
"examples":["Beginner: for f(x)=x², x=2, h=1, the estimate is (9−1)/2=4.","Intermediate: with h=0.1 the estimate is (4.41−3.61)/0.2=4 in exact arithmetic.","Applied: a numerical gradient can check a model's analytical gradient, but the step size and numerical scale affect the comparison."],
"misconception":"Making h arbitrarily small does not guarantee a better floating-point estimate.",
"question":"For f(x)=x², x=2 and h=1, what is the central-difference estimate?","options":["4","2","8"],"feedback":"Compute (f(3)−f(1))/(2×1)=(9−1)/2=4.",
"code":"def central_difference(f, x, h):\n    return (f(x+h)-f(x-h))/(2*h)\n\nprint(central_difference(lambda x: x*x, 2, 1))  # 4.0","lab":"finite-difference",
"reference":("MIT 18.01: Single Variable Calculus", "https://ocw.mit.edu/courses/18-01-single-variable-calculus-fall-2006/")},
}
