import pandas as pd
import matplotlib.pyplot as plt


def main():
    prenume = "Emil"
    nume = "Bădici"
    X = len(prenume)
    Y = len(nume)

    df = pd.read_csv("data.csv")

    df[["Durata", "Puls", "MaxPuls", "Calorii"]].plot(marker="o", markersize=3, figsize=(10, 5))
    plt.title("Toate valorile (Durata, Puls, MaxPuls, Calorii)")
    plt.xlabel("Index")
    plt.ylabel("Valoare")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    df[["Durata", "Puls", "Calorii"]].head(X).plot(marker="o", figsize=(8, 4.5))
    plt.title(f"Primele {X} valori (Durata, Puls, Calorii)")
    plt.xlabel("Index")
    plt.ylabel("Valoare")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    last_y = df[["Durata", "Puls"]].tail(Y)
    plt.figure(figsize=(8, 4.5))
    plt.plot(last_y.index, last_y["Durata"], color="orange", marker=".", markersize=10, label="Durata")
    plt.plot(last_y.index, last_y["Puls"], color="blue", marker=".", markersize=10, label="Puls")
    plt.title(f"Ultimele {Y} valori (Durata si Puls) - X%6 = {X % 6} (oranj, albastru, punct)")
    plt.xlabel("Index")
    plt.ylabel("Valoare")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()