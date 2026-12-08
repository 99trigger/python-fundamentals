produto = {
    "Nome": "Arroz",
    "Preço": 25.50,
    "Quantidade": 10 
}


produto["Categoria"] = "Alimentos"

for i in produto:
    print(produto[i])



###############333333
produto = {
    "Nome": "Arroz",
    "Preço": 25.50,
    "Quantidade": 10 
}
produto["Quantidade"] = 15


for i in produto:
    print(f"{i}: {produto[i]}")