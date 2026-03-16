"""Experimente de performanta pentru TSP."""

from __future__ import annotations

from time import perf_counter

import matplotlib.pyplot as plt

from backtracking import rezolva_tsp_backtracking
from io_utils import genereaza_matrice_aleatorie as _genereaza_matrice_aleatorie
from nearest_neighbor import rezolva_tsp_nn, rezolva_tsp_nn_multistart, rezolva_tsp_nn_timp


def genereaza_matrice_aleatorie(n: int, seed: int | None = None) -> list[list[int]]:
    """Genereaza o matrice de distante NxN simetrica cu valori in [1, 100].

    Args:
        n: Numarul de orase.
        seed: Seed optional pentru reproductibilitate.

    Returns:
        Matricea de distante.
    """
    return _genereaza_matrice_aleatorie(n, seed=seed)


def masoara_timp_bt(n: int, matrice: list[list[int]], mod: str, **kwargs: int | float) -> float:
    """Masoara timpul de executie pentru backtracking pe o instanta data.

    Args:
        n: Numarul de orase.
        matrice: Matricea de distante.
        mod: Modul de oprire.
        **kwargs: Parametri suplimentari trimisi mai departe.

    Returns:
        Timpul de executie in secunde.
    """
    start_time = perf_counter()
    rezolva_tsp_backtracking(n, matrice, mod=mod, **kwargs)
    return perf_counter() - start_time


def masoara_timp_nn(n: int, matrice: list[list[int]], multistart: bool = False) -> float:
    """Masoara timpul de executie pentru NN pe o instanta data.

    Args:
        n: Numarul de orase.
        matrice: Matricea de distante.
        multistart: Daca este ``True``, ruleaza varianta multistart.

    Returns:
        Timpul de executie in secunde.
    """
    start_time = perf_counter()
    if multistart:
        rezolva_tsp_nn_multistart(n, matrice)
    else:
        rezolva_tsp_nn(n, matrice, start=0)
    return perf_counter() - start_time


def ruleaza_experiment() -> dict[str, list[float] | list[int]]:
    """Ruleaza experimentul principal: timpi de executie pentru mai multe N.

    Returns:
        Un dictionar cu seriile de date folosite la graficul de timpi.
    """
    valori_n_bt = [5, 8, 10, 12]
    valori_n_nn = [5, 8, 10, 12, 15, 20, 30, 50]

    date = {
        "n_bt": valori_n_bt,
        "n_nn": valori_n_nn,
        "bt_prima": [],
        "bt_y": [],
        "nn": [],
        "nn_multistart": [],
    }

    for n in valori_n_nn:
        matrice = genereaza_matrice_aleatorie(n, seed=42 + n)
        date["nn"].append(masoara_timp_nn(n, matrice, multistart=False))
        date["nn_multistart"].append(masoara_timp_nn(n, matrice, multistart=True))

        if n in valori_n_bt:
            date["bt_prima"].append(masoara_timp_bt(n, matrice, mod="prima"))
            date["bt_y"].append(masoara_timp_bt(n, matrice, mod="y_solutii", y_max=n))

    genereaza_grafic_timpi(date)
    return date


def genereaza_grafic_timpi(date: dict[str, list[float] | list[int]]) -> None:
    """Genereaza graficul 1 (timpi de rulare) si il salveaza ca PNG.

    Args:
        date: Datele colectate de ``ruleaza_experiment``.
    """
    fig, axe = plt.subplots(1, 2, figsize=(14, 5))

    axe[0].plot(date["n_bt"], date["bt_prima"], marker="o", label="BT prima")
    axe[0].plot(date["n_bt"], date["bt_y"], marker="o", label="BT y_solutii")
    axe[0].plot(date["n_nn"], date["nn"], marker="s", label="NN start=0")
    axe[0].plot(date["n_nn"], date["nn_multistart"], marker="s", label="NN multistart")
    axe[0].set_title("Timp de executie")
    axe[0].set_xlabel("N")
    axe[0].set_ylabel("Secunde")
    axe[0].grid(True, alpha=0.3)
    axe[0].legend()

    axe[1].plot(date["n_bt"], date["bt_prima"], marker="o", label="BT prima")
    axe[1].plot(date["n_bt"], date["bt_y"], marker="o", label="BT y_solutii")
    axe[1].plot(date["n_nn"], date["nn"], marker="s", label="NN start=0")
    axe[1].plot(date["n_nn"], date["nn_multistart"], marker="s", label="NN multistart")
    axe[1].set_title("Timp de executie (log)")
    axe[1].set_xlabel("N")
    axe[1].set_ylabel("Secunde")
    axe[1].set_yscale("log")
    axe[1].grid(True, alpha=0.3)
    axe[1].legend()

    fig.tight_layout()
    fig.savefig("comparare_performanta.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


def genereaza_grafic_calitate(
    n: int = 15,
    timpi_secunde: tuple[int, ...] = (60, 120, 300),
    seed: int = 42,
) -> list[tuple[int, int, int]]:
    """Genereaza graficul 2 (calitate la timp fix) si il salveaza ca PNG.

    Args:
        n: Dimensiunea instantei TSP.
        timpi_secunde: Bugetele de timp testate.
        seed: Seed pentru generarea matricei.

    Returns:
        O lista de tupluri ``(timp, cost_bt, cost_nn)``.
    """
    matrice = genereaza_matrice_aleatorie(n, seed=seed)
    date: list[tuple[int, int, int]] = []

    for timp_secunde in timpi_secunde:
        _, cost_bt, _, _ = rezolva_tsp_backtracking(n, matrice, mod="timp", timp_max=timp_secunde)
        _, cost_nn, _, _ = rezolva_tsp_nn_timp(n, matrice, timp_max=timp_secunde)
        date.append((timp_secunde, cost_bt, cost_nn))

    etichete = [str(timp) for timp, _, _ in date]
    costuri_bt = [cost_bt for _, cost_bt, _ in date]
    costuri_nn = [cost_nn for _, _, cost_nn in date]
    pozitii = range(len(date))

    fig, ax = plt.subplots(figsize=(8, 5))
    latime = 0.35
    ax.bar([pozitie - latime / 2 for pozitie in pozitii], costuri_bt, width=latime, label="BT timp")
    ax.bar([pozitie + latime / 2 for pozitie in pozitii], costuri_nn, width=latime, label="NN timp")
    ax.set_title(f"Calitatea solutiei pentru N={n}")
    ax.set_xlabel("Timp (secunde)")
    ax.set_ylabel("Cost")
    ax.set_xticks(list(pozitii), etichete)
    ax.grid(True, axis="y", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig("comparare_calitate_timp_fix.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    return date


def genereaza_grafic_gap(
    valori_n: tuple[int, ...] = (5, 7, 8, 10, 12),
    seed: int = 42,
) -> list[tuple[int, float]]:
    """Genereaza graficul 3 (gap% fata de optim) si il salveaza ca PNG.

    Args:
        valori_n: Dimensiunile testate.
        seed: Seed de baza folosit pentru generarea instantelor.

    Returns:
        O lista de tupluri ``(n, gap_percent)``.
    """
    date: list[tuple[int, float]] = []

    for n in valori_n:
        matrice = genereaza_matrice_aleatorie(n, seed=seed + n)
        _, cost_bt, _, _ = rezolva_tsp_backtracking(n, matrice, mod="toate")
        _, cost_nn, _ = rezolva_tsp_nn_multistart(n, matrice)
        gap = ((cost_nn - cost_bt) / cost_bt * 100.0) if cost_bt else 0.0
        date.append((n, gap))

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot([n for n, _ in date], [gap for _, gap in date], marker="o")
    ax.set_title("Gap NN fata de optimul BT")
    ax.set_xlabel("N")
    ax.set_ylabel("Gap (%)")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig("gap_nn_vs_bt.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    return date


if __name__ == "__main__":
    ruleaza_experiment()