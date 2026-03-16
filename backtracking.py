"""Rezolvare TSP prin backtracking cu moduri multiple de oprire."""

from __future__ import annotations

from dataclasses import dataclass, field
from time import perf_counter


MODURI_PERMISE = {"prima", "toate", "timp", "y_solutii"}


@dataclass
class _StareBacktracking:
    """Stare interna pentru cautarea backtracking."""

    best_cost: float = float("inf")
    best_path: list[int] = field(default_factory=list)
    solutions_found: int = 0
    should_stop: bool = False


def rezolva_tsp_backtracking(
    n: int,
    matrice: list[list[int]],
    mod: str = "toate",
    timp_max: float | None = None,
    y_max: int | None = None,
    start: int = 0,
) -> tuple[list[int], int, int, float]:
    """Rezolva TSP prin backtracking.

    Args:
        n: Numarul de orase.
        matrice: Matricea de distante.
        mod: Modul de oprire: ``prima``, ``toate``, ``timp`` sau ``y_solutii``.
        timp_max: Limita de timp in secunde pentru modul ``timp``.
        y_max: Numarul maxim de solutii complete pentru modul ``y_solutii``.
        start: Orasul de plecare.

    Returns:
        Un tuplu ``(traseu, cost, solutii_gasite, timp_executie)``.

    Raises:
        ValueError: Daca parametrii de intrare sunt invalizi.
    """
    if mod not in MODURI_PERMISE:
        raise ValueError(f"Mod invalid: {mod}. Moduri permise: {sorted(MODURI_PERMISE)}")
    if n <= 0:
        raise ValueError("N trebuie sa fie pozitiv.")
    if len(matrice) != n or any(len(linie) != n for linie in matrice):
        raise ValueError("Matricea trebuie sa fie de dimensiune NxN.")
    if mod == "timp" and (timp_max is None or timp_max <= 0):
        raise ValueError("Pentru modul 'timp' trebuie furnizat un timp_max pozitiv.")
    if mod == "y_solutii" and (y_max is None or y_max <= 0):
        raise ValueError("Pentru modul 'y_solutii' trebuie furnizat un y_max pozitiv.")

    start_time = perf_counter()
    stare = _StareBacktracking()

    if n == 1:
        return [start, start], 0, 1, perf_counter() - start_time

    vizitat = [False] * n
    vizitat[start] = True
    traseu = [start]

    def verifica_timp() -> bool:
        if mod != "timp":
            return False
        if perf_counter() - start_time >= float(timp_max):
            stare.should_stop = True
            return True
        return False

    def exploreaza(oras_curent: int, cost_curent: int) -> None:
        if stare.should_stop or verifica_timp():
            return

        if len(traseu) == n:
            if n > 2 and traseu[1] > traseu[-1]:
                return

            cost_total = cost_curent + matrice[oras_curent][start]
            stare.solutions_found += 1

            if cost_total < stare.best_cost:
                stare.best_cost = cost_total
                stare.best_path = traseu.copy()

            if mod == "prima":
                stare.should_stop = True
            elif mod == "y_solutii" and stare.solutions_found >= int(y_max):
                stare.should_stop = True
            return

        for urmator in range(n):
            if stare.should_stop or verifica_timp():
                return
            if vizitat[urmator]:
                continue

            cost_nou = cost_curent + matrice[oras_curent][urmator]
            if mod == "timp" and cost_nou >= stare.best_cost:
                continue

            vizitat[urmator] = True
            traseu.append(urmator)
            exploreaza(urmator, cost_nou)
            traseu.pop()
            vizitat[urmator] = False

    exploreaza(start, 0)
    elapsed = perf_counter() - start_time

    if not stare.best_path:
        return [], 0, stare.solutions_found, elapsed

    return stare.best_path + [start], int(stare.best_cost), stare.solutions_found, elapsed