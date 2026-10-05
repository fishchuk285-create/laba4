import sympy as sp

def solve_simple_equation() -> str:
    """Розв'язує рівняння x^2 - 4 = 0 за допомогою SymPy."""
    x = sp.Symbol('x')
    solutions = sp.solve(x**2 - 4, x)
    return f"Розв'язки рівняння x^2 - 4 = 0: {solutions}"