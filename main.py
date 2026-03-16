"""Punct de intrare pentru laboratorul TSP."""

from __future__ import annotations

import argparse

from backtracking import rezolva_tsp_backtracking
from io_utils import citeste_matrice, formateaza_traseu
from nearest_neighbor import rezolva_tsp_nn, rezolva_tsp_nn_multistart, rezolva_tsp_nn_timp
from nn_aima import rezolva_tsp_nn_aima, rezolva_tsp_nn_aima_multistart


def construieste_parser() -> argparse.ArgumentParser:
    """Construieste parserul pentru linia de comanda.

    Returns:
        Parserul configurat.
    """
    parser = argparse.ArgumentParser(description="Rezolvare TSP: backtracking si nearest neighbor")
    parser.add_argument("fisier", help="Fisierul cu matricea de distante")
    parser.add_argument("--algoritm", choices=["bt", "nn", "nn_aima"], default="bt")
    parser.add_argument("--mod", choices=["prima", "toate", "timp", "y_solutii"], default="toate")
    parser.add_argument("--timp", type=float, default=60.0, help="Limita de timp in secunde")
    parser.add_argument("--y", type=int, default=10, help="Numarul de solutii pentru modul y_solutii")
    parser.add_argument("--start", type=int, default=0, help="Orasul de start pentru NN")
    return parser


def ruleaza_backtracking(n: int, matrice: list[list[int]], args: argparse.Namespace) -> None:
    """Ruleaza varianta backtracking si afiseaza rezultatul.

    Args:
        n: Numarul de orase.
        matrice: Matricea de distante.
        args: Argumentele din linia de comanda.
    """
    traseu, cost, solutii, timp_executie = rezolva_tsp_backtracking(
        n,
        matrice,
        mod=args.mod,
        timp_max=args.timp,
        y_max=args.y,
    )
    print(f"Algoritm: backtracking ({args.mod})")
    print(f"N: {n}")
    print(f"Traseu gasit: {formateaza_traseu(traseu) if traseu else 'N/A'}")
    print(f"Cost minim: {cost}")
    print(f"Solutii gasite: {solutii}")
    print(f"Timp executie: {timp_executie:.6f} secunde")


def ruleaza_nn(n: int, matrice: list[list[int]], args: argparse.Namespace) -> None:
    """Ruleaza varianta NN manuala si afiseaza rezultatul.

    Args:
        n: Numarul de orase.
        matrice: Matricea de distante.
        args: Argumentele din linia de comanda.
    """
    print("Algoritm: nearest neighbor (manual)")
    print(f"N: {n}")

    if args.mod == "prima":
        traseu, cost = rezolva_tsp_nn(n, matrice, start=args.start)
        print(f"Start: {args.start}")
        print(f"Traseu: {formateaza_traseu(traseu)}")
        print(f"Cost: {cost}")
        return

    if args.mod == "y_solutii":
        best_traseu, best_cost, rezultate = rezolva_tsp_nn_multistart(n, matrice)
        for start, traseu, cost in rezultate:
            print(f"Start {start}: {formateaza_traseu(traseu)} (cost={cost})")
        print(f"Cel mai bun traseu: {formateaza_traseu(best_traseu)}")
        print(f"Cel mai bun cost: {best_cost}")
        return

    if args.mod == "timp":
        best_traseu, best_cost, iteratii, timp_executie = rezolva_tsp_nn_timp(n, matrice, timp_max=args.timp)
        print(f"Iteratii: {iteratii}")
        print(f"Traseu: {formateaza_traseu(best_traseu)}")
        print(f"Cost: {best_cost}")
        print(f"Timp executie: {timp_executie:.6f} secunde")
        return

    best_traseu, best_cost, rezultate = rezolva_tsp_nn_multistart(n, matrice)
    for start, traseu, cost in rezultate:
        print(f"Start {start}: {formateaza_traseu(traseu)} (cost={cost})")
    print(f"Cel mai bun traseu: {formateaza_traseu(best_traseu)}")
    print(f"Cel mai bun cost: {best_cost}")


def ruleaza_nn_aima(n: int, matrice: list[list[int]], args: argparse.Namespace) -> None:
    """Ruleaza varianta NN bazata pe aima3 si afiseaza rezultatul.

    Args:
        n: Numarul de orase.
        matrice: Matricea de distante.
        args: Argumentele din linia de comanda.
    """
    print("Algoritm: nearest neighbor (aima3)")
    print(f"N: {n}")

    if args.mod == "prima":
        traseu, cost = rezolva_tsp_nn_aima(n, matrice, start=args.start)
        print(f"Start: {args.start}")
        print(f"Traseu: {formateaza_traseu(traseu)}")
        print(f"Cost: {cost}")
        return

    best_traseu, best_cost, rezultate = rezolva_tsp_nn_aima_multistart(n, matrice)
    for start, traseu, cost in rezultate:
        print(f"Start {start}: {formateaza_traseu(traseu)} (cost={cost})")
    print(f"Cel mai bun traseu: {formateaza_traseu(best_traseu)}")
    print(f"Cel mai bun cost: {best_cost}")


def main() -> None:
    """Punct de intrare principal pentru aplicatie."""
    parser = construieste_parser()
    args = parser.parse_args()
    n, matrice = citeste_matrice(args.fisier)

    if args.algoritm == "bt":
        ruleaza_backtracking(n, matrice, args)
    elif args.algoritm == "nn":
        ruleaza_nn(n, matrice, args)
    else:
        ruleaza_nn_aima(n, matrice, args)


if __name__ == "__main__":
    main()