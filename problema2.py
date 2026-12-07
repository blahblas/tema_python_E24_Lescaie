import pandas as pd
import matplotlib.pyplot as plt

X = 7
Y = 7

# Citirea datelor din fisier (inlocuieste cu pd.read_excel("data.xlsx") daca fisierul e .xlsx)
df = pd.read_csv("data.csv")

# 1. Toate valorile (Durata, Puls, MaxPuls, Calorii)
df[["Durata", "Puls", "MaxPuls", "Calorii"]].plot()
plt.title("Toate valorile (Durata, Puls, MaxPuls, Calorii)")
plt.xlabel("Index")
plt.ylabel("Valoare")
plt.show()

# 2. Primele X=7 valori (Durata, Puls, Calorii)
df[["Durata", "Puls", "Calorii"]].head(X).plot()
plt.title(f"Primele {X} valori (Durata, Puls, Calorii)")
plt.xlabel("Index")
plt.ylabel("Valoare")
plt.show()

# 3. Ultimele Y=7 valori (Durata si Puls)
# X = 7 -> X % 6 == 1 -> culori: albastru, galben | marker: Triunghi in sus ('^')
ultimele_y = df[["Durata", "Puls"]].tail(Y)

plt.plot(ultimele_y.index, ultimele_y["Durata"], color="blue", marker="^", label="Durata")
plt.plot(ultimele_y.index, ultimele_y["Puls"], color="yellow", marker="^", label="Puls")
plt.title(f"Ultimele {Y} valori (Durata si Puls)")
plt.xlabel("Index")
plt.ylabel("Valoare")
plt.legend()
plt.show()