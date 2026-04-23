import pandas as pd


# carregar dados
df = pd.read_csv("data/vendas.csv")

print("\n Dados:")
print(df)

# criar faturamento
df["faturamento"] = df["quantidade"] * df["preco"]

# total geral
total = df["faturamento"].sum()
print("\n Faturamento total:", total)

# produtos mais vendidos
print("\n Quantidade vendida por produto:")
print(df.groupby("produto")["quantidade"].sum())

# produtos que mais faturaram
print("\n Faturamento por produto:")
print(df.groupby("produto")["faturamento"].sum())

import matplotlib.pyplot as plt
faturamento_produto = df.groupby("produto")["faturamento"].sum()

faturamento_produto.plot(kind="bar")

plt.title("Faturamento por produto")

plt.xlabel("Produto")
plt.ylabel("Faturamento")

plt.show

quantidade_produto = df.groupby("produto")["quantidade"].sum()

quantidade_produto.plot(kind="bar")

plt.title("Quantidade vendida por produto")
plt.xlabel("Produto")
plt.ylabel("Quantidade")

plt.show()