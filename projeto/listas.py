# 1. Criando uma lista vazia
lista_compras = []
print("=== Bem-vindo ao gerenciador de compras! ===")
# 2. Adicionando itens com um loop
while True:
    item = input("Digite um item para a lista (ou 'sair' para finalizar): ")

    if item.lower() == 'sair':
        break
    
    # O método append() adiciona o item ao final da lista
    lista_compras.append(item)
    print(f"'(item)' foi adicionado com sucesso!")
# 3. Exibindo o tamanho da lista
total_itens = len(lista_compras)
print(f"\nVocê adicionou um total de {total_itens} itens.")

# 4. Mostrando os itens usando um lopp 'for'
print("\nSua lista de compras finalizada:")
for i, item in enumerate(lista_compras, start=1):
    print(f"{i}. {item}")

print("\n=== Fim do programa ===")