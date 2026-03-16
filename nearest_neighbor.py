"""Implementari manuale pentru euristica Nearest Neighbor."""

from __future__ import annotations

from time import perf_counter


def rezolva_tsp_nn(
    n: int,
    matrice: list[list[int]],
    start: int = 0,
) -> tuple[list[int], int]:
    """Construieste un tur TSP prin euristica celui mai apropiat vecin.

    Args:
        n: Numarul de orase.
        matrice: Matricea de distante.
        start: Orasul de pornire.

    Returns:
        Un tuplu ``(traseu, cost)``.

    Raises:
        ValueError: Daca datele de intrare sunt invalide.
    """
    if n <= 0:
        raise ValueError("N trebuie sa fie pozitiv.")
    if len(matrice) != n or any(len(linie) != n for linie in matrice):
        raise ValueError("Matricea trebuie sa fie de dimensiune NxN.")
    if not 0 <= start < n:
        raise ValueError("Start invalid.")

    if n == 1:
        return [start, start], 0

    vizitat = [False] * n
    vizitat[start] = True
    traseu = [start]
    cost_total = 0
    oras_curent = start

    for _ in range(n - 1):
        candidat = None
        distanta_minima = float("inf")
        for oras in range(n):
            if vizitat[oras]:
                continue
            distanta = matrice[oras_curent][oras]
            if distanta < distanta_minima:
                distanta_minima = distanta
                candidat = oras

        if candidat is None:
            break

        traseu.append(candidat)
        vizitat[candidat] = True
        cost_total += int(distanta_minima)
        oras_curent = candidat

    cost_total += matrice[oras_curent][start]
    return traseu + [start], int(cost_total)


def rezolva_tsp_nn_multistart(
    n: int,
    matrice: list[list[int]],
) -> tuple[list[int], int, list[tuple[int, list[int], int]]]:
    """Ruleaza Nearest Neighbor din toate punctele de start.

    Args:
        n: Numarul de orase.
        matrice: Matricea de distante.

    Returns:
        Un tuplu ``(best_traseu, best_cost, rezultate)``.
    """
    rezultate: list[tuple[int, list[int], int]] = []
    best_traseu: list[int] = []
    best_cost = float("inf")

    for start in range(n):
        traseu, cost = rezolva_tsp_nn(n, matrice, start=start)
        rezultate.append((start, traseu, cost))
        if cost < best_cost:
            best_cost = cost
            best_traseu = traseu

    return best_traseu, int(best_cost), rezultate


def rezolva_tsp_nn_timp(
    n: int,
    matrice: list[list[int]],
    timp_max: float,
) -> tuple[list[int], int, int, float]:
    """Ruleaza NN repetat pana la expirarea timpului.

    Args:
        n: Numarul de orase.
        matrice: Matricea de distante.
        timp_max: Bugetul de timp in secunde.

    Returns:
        Un tuplu ``(best_traseu, best_cost, iteratii, timp_executie)``.

    Raises:
        ValueError: Daca ``timp_max`` nu este pozitiv.
    """
    if timp_max <= 0:
        raise ValueError("timp_max trebuie sa fie pozitiv.")

    start_time = perf_counter()
    iteratii = 0
    best_traseu: list[int] = []
    best_cost = float("inf")

    while perf_counter() - start_time < timp_max:
        start = iteratii % n
        traseu, cost = rezolva_tsp_nn(n, matrice, start=start)
        iteratii += 1
        if cost < best_cost:
            best_cost = cost
            best_traseu = traseu

    if iteratii == 0:
        best_traseu, best_cost = rezolva_tsp_nn(n, matrice, start=0)
        iteratii = 1

    return best_traseu, int(best_cost), iteratii, perf_counter() - start_time