"""Wrapper peste implementarea nearest_neighbor_tsp din aima3."""

from __future__ import annotations


def _import_nearest_neighbor_tsp():
    try:
        from aima3.search import nearest_neighbor_tsp
    except ImportError as exc:
        raise ImportError(
            "Pachetul 'aima3' nu este instalat. Ruleaza: pip install aima3"
        ) from exc
    return nearest_neighbor_tsp


def _matrice_in_distante(n: int, matrice: list[list[int]]) -> tuple[list[int], dict[int, dict[int, int]]]:
    orase = list(range(n))
    distante = {
        oras: {vecin: matrice[oras][vecin] for vecin in range(n) if vecin != oras}
        for oras in range(n)
    }
    return orase, distante


def _calculeaza_cost(matrice: list[list[int]], traseu: list[int]) -> int:
    cost = 0
    for index in range(len(traseu) - 1):
        cost += matrice[traseu[index]][traseu[index + 1]]
    return cost


def rezolva_tsp_nn_aima(
    n: int,
    matrice: list[list[int]],
    start: int = 0,
) -> tuple[list[int], int]:
    """Ruleaza nearest neighbor folosind biblioteca aima3.

    Args:
        n: Numarul de orase.
        matrice: Matricea de distante.
        start: Orasul de pornire.

    Returns:
        Un tuplu ``(traseu, cost)``.
    """
    nearest_neighbor_tsp = _import_nearest_neighbor_tsp()
    orase, distante = _matrice_in_distante(n, matrice)
    traseu = list(nearest_neighbor_tsp(start, orase, distante))
    traseu_inchis = traseu + [start]
    return traseu_inchis, _calculeaza_cost(matrice, traseu_inchis)


def rezolva_tsp_nn_aima_multistart(
    n: int,
    matrice: list[list[int]],
) -> tuple[list[int], int, list[tuple[int, list[int], int]]]:
    """Ruleaza nearest neighbor aima3 din toate orasele ca punct de start.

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
        traseu, cost = rezolva_tsp_nn_aima(n, matrice, start=start)
        rezultate.append((start, traseu, cost))
        if cost < best_cost:
            best_cost = cost
            best_traseu = traseu

    return best_traseu, int(best_cost), rezultate