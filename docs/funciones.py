"""Funciones del proyecto integrador: atlas de cónicas rotadas."""

import numpy as np
import sympy as sp

x, y, u, v = sp.symbols("x y u v", real=True)


def coeficientes(expresion):
    """Regresa los coeficientes A, B, C, D, E, F de Ax² + Bxy + Cy² + Dx + Ey + F."""
    P = sp.Poly(expresion, x, y)
    monomios = [x**2, x*y, y**2, x, y, 1]
    return [P.coeff_monomial(m) for m in monomios]


def clasificar_conica(A, B, C):
    """Clasifica la cónica según el discriminante B² - 4AC."""
    if A == 0 and B == 0 and C == 0:
        raise ValueError("No es una ecuación de segundo grado: A, B y C son cero")

    discriminante = B**2 - 4*A*C

    if discriminante < 0:
        return "elipse"
    elif discriminante == 0:
        return "parábola"
    else:
        return "hipérbola"


def angulo_rotacion(A, B, C):
    """Ángulo θ (en radianes) que elimina el término xy: tan(2θ) = B / (A - C)."""
    # Nota: aquí el ángulo va en RADIANES, porque SymPy y NumPy trabajan en radianes.
    # En el Calentamiento 2 lo calcularon en GRADOS; para mostrarlo en grados usen sp.deg(theta).
    if B == 0:
        return sp.Integer(0)
    if A == C:
        return sp.pi / 4
    return sp.atan(B / (A - C)) / 2


def matriz_rotacion(theta):
    """Matriz de rotación de NumPy (2 × 2) para un ángulo theta en radianes."""
    t = float(theta)  # NumPy necesita un número, no un símbolo de SymPy
    return np.array([
        [np.cos(t), -np.sin(t)],
        [np.sin(t),  np.cos(t)]
    ])
