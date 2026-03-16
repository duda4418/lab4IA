"""Utilitare pentru citirea si generarea instantelor TSP."""

from __future__ import annotations

import random
from pathlib import Path


def citeste_matrice(cale: str | Path) -> tuple[int, list[list[int]]]:
    """Citeste o matrice de distante din fisier.

    Args:
        cale: Calea catre fisierul de intrare.

    Returns:
        Un tuplu ``(n, matrice)``.

    Raises:
        FileNotFoundError: Daca fisierul nu exista.
        ValueError: Daca formatul fisierului este invalid.
    """
    path = Path(cale)
    continut = [linie.strip() for linie in path.read_text(encoding="utf-8").splitlines() if linie.strip()]
    if not continut:
        raise ValueError("Fisierul de intrare este gol.")

    try:
        n = int(continut[0])
    except ValueError as exc:
        raise ValueError("Prima linie trebuie sa contina un numar intreg N.") from exc

    if len(continut[1:]) != n:
        raise ValueError(f"Fisierul trebuie sa contina exact {n} linii de matrice.")

    matrice: list[list[int]] = []
    for index, linie in enumerate(continut[1:], start=1):
        valori = [int(element) for element in linie.split()]
        if len(valori) != n:
            raise ValueError(f"Linia {index + 1} trebuie sa contina exact {n} valori.")
        matrice.append(valori)

    return n, matrice


def genereaza_matrice_aleatorie(n: int, seed: int | None = None) -> list[list[int]]:
    """Genereaza o matrice de distante simetrica.

    Args:
        n: Numarul de orase.
        seed: Seed optional pentru reproductibilitate.

    Returns:
        Matricea simetrica de distante.

    Raises:
        ValueError: Daca ``n`` este mai mic decat 2.
    """
    if n < 2:
        raise ValueError("N trebuie sa fie cel putin 2.")

    generator = random.Random(seed)
    matrice = [[0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            distanta = generator.randint(1, 100)
            matrice[i][j] = distanta
            matrice[j][i] = distanta
    return matrice


def formateaza_traseu(traseu: list[int]) -> str:
    """Transforma un traseu intr-un sir usor de afisat.

    Args:
        traseu: Lista oraselor in ordinea vizitarii.

    Returns:
        Reprezentarea textuala a traseului.
    """
    return " -> ".join(str(oras) for oras in traseu)