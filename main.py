from product import Product
from customer import Customer
from basket import Basket
from order import Order
from exceptions import (
    PaoBreadException,
    InvalidProductException,
    InvalidCustomerException,
    InvalidOrderException,
    InvalidBasketException,
    ProductNotAvailableException,
    EmptyBasketException,
)
import database

products_db, customers_db, orders_db = database.carregar_dados()
active_basket = None


# =====================================================================
# GERENCIAMENTO DE PRODUTOS
# =====================================================================

def list_products():
    print("\n--- [ Lista de Produtos ] ---")
    if not products_db:
        print("Nenhum produto cadastrado.")
        return False
    for p in products_db.values():
        status = "Disponível" if p.available else "Indisponível"
        print(f"ID: {p.id} | Nome: {p.name} | Preço: R${p.price:.2f} | Status: {status}")
    return True


def create_product_menu():
    print("\n--- [ Cadastrar Produto ] ---")
    try:
        product_id = int(input("ID do Produto: "))
        if product_id in products_db:
            print("✗ Erro: Já existe um produto com este ID.")
            return

        name = input("Nome do Produto: ").strip()
        description = input("Descrição: ").strip()
        price = float(input("Preço (R$): "))

        product = Product(product_id, name, description, price)
        products_db[product_id] = product
        print(f"✓ Produto '{product.name}' cadastrado com sucesso!")
    except ValueError:
        print("✗ Entrada inválida! ID deve ser inteiro e Preço deve ser numérico.")
    except InvalidProductException as e:
        print(f"✗ Erro de validação: {e}")


def edit_product_menu():
    print("\n--- [ Editar Produto ] ---")
    if not list_products():
        return
    
    try:
        product_id = int(input("\nDigite o ID do produto que deseja editar: "))
        if product_id not in products_db:
            print("✗ Produto não encontrado.")
            return
        
        product = products_db[product_id]
        print(f"Editando: {product.name}")
        
        # Deixar em branco mantém o valor atual
        new_name = input(f"Novo Nome [{product.name}]: ").strip()
        new_desc = input(f"Nova Descrição [{product.description}]: ").strip()
        price_input = input(f"Novo Preço [{product.price:.2f}]: ").strip()
        avail_input = input(f"Disponível (S/N) [{'S' if product.available else 'N'}]: ").strip().upper()
        
        if new_name:
            product.name = new_name
        if new_desc:
            product.description = new_desc
        if price_input:
            product.price = float(price_input)
        if avail_input in ['S', 'N']:
            product.available = (avail_input == 'S')
            
        print(f"✓ Produto ID #{product_id} atualizado com sucesso!")
    except ValueError:
        print("✗ Entrada inválida! Verifique os valores numéricos.")
    except InvalidProductException as e:
        print(f"✗ Erro de validação: {e}")


def delete_product_menu():
    print("\n--- [ Excluir Produto ] ---")
    if not list_products():
        return
    
    try:
        product_id = int(input("\nDigite o ID do produto que deseja excluir: "))
        if product_id in products_db:
            removed = products_db.pop(product_id)
            print(f"✓ Produto '{removed.name}' removido com sucesso!")
        else:
            print("✗ Produto não encontrado.")
    except ValueError:
        print("✗ ID deve ser um número inteiro.")


def products_submenu():
    while True:
        print("\n--- [ SUBMENU: PRODUTOS ] ---")
        print("1. Listar Produtos")
        print("2. Cadastrar Novo Produto")
        print("3. Editar Produto Existente")
        print("4. Excluir Produto")
        print("5. Voltar ao Menu Principal")
        
        op = input("Escolha uma opção: ").strip()
        if op == "1": list_products()
        elif op == "2": create_product_menu()
        elif op == "3": edit_product_menu()
        elif op == "4": delete_product_menu()
        elif op == "5": break
        else: print("Opção inválida.")


# =====================================================================
# GERENCIAMENTO DE CLIENTES
# =====================================================================

def list_customers():
    print("\n--- [ Lista de Clientes ] ---")
    if not customers_db:
        print("Nenhum cliente cadastrado.")
        return False
    for c in customers_db.values():
        print(f"ID: {c.id} | Nome: {c.name} | Email: {c.email} | Tel: {c.phone}")
    return True


def create_customer_menu():
    global active_basket
    print("\n--- [ Cadastrar Cliente ] ---")
    try:
        customer_id = int(input("ID do Cliente: "))
        if customer_id in customers_db:
            print("✗ Erro: Já existe um cliente com este ID.")
            return

        name = input("Nome: ").strip()
        email = input("Email: ").strip()
        password = input("Senha (mínimo 6 caracteres): ").strip()
        phone = input("Telefone: ").strip()
        address = input("Endereço: ").strip()

        customer = Customer(customer_id, name, email, password, phone, address)
        customers_db[customer_id] = customer
        
        # Define automaticamente como o carrinho ativo para facilitar testes rápidos
        active_basket = Basket(customer)
        print(f"✓ Cliente '{customer.name}' cadastrado! Carrinho ativo inicializado.")
    except ValueError:
        print("✗ Entrada inválida! ID deve ser um número inteiro.")
    except InvalidCustomerException as e:
        print(f"✗ Erro de validação: {e}")


def edit_customer_menu():
    print("\n--- [ Editar Cliente ] ---")
    if not list_customers():
        return
    
    try:
        customer_id = int(input("\nDigite o ID do cliente que deseja editar: "))
        if customer_id not in customers_db:
            print("✗ Cliente não encontrado.")
            return
        
        customer = customers_db[customer_id]
        print(f"Editando dados de: {customer.name}")
        
        new_name = input(f"Novo Nome [{customer.name}]: ").strip()
        new_email = input(f"Novo Email [{customer.email}]: ").strip()
        new_phone = input(f"Novo Telefone [{customer.phone}]: ").strip()
        new_address = input(f"Novo Endereço [{customer.address}]: ").strip()
        
        if new_name: customer.name = new_name
        if new_email: customer.email = new_email
        if new_phone: customer.phone = new_phone
        if new_address: customer.address = new_address
        
        print(f"✓ Dados do cliente ID #{customer_id} atualizados com sucesso!")
    except InvalidCustomerException as e:
        print(f"✗ Erro de validação: {e}")
    except ValueError:
        print("✗ Entrada inválida.")


def delete_customer_menu():
    global active_basket
    print("\n--- [ Excluir Cliente ] ---")
    if not list_customers():
        return
    
    try:
        customer_id = int(input("\nDigite o ID do cliente que deseja excluir: "))
        if customer_id in customers_db:
            removed = customers_db.pop(customer_id)
            # Se o cliente deletado possuía o carrinho ativo, limpamos o carrinho
            if active_basket and active_basket.customer.id == customer_id:
                active_basket = None
            print(f"✓ Cliente '{removed.name}' removido com sucesso!")
        else:
            print("✗ Cliente não encontrado.")
    except ValueError:
        print("✗ ID deve ser um número inteiro.")


def customers_submenu():
    while True:
        print("\n--- [ SUBMENU: CLIENTES ] ---")
        print("1. Listar Clientes")
        print("2. Cadastrar Novo Cliente")
        print("3. Editar Cliente Existente")
        print("4. Excluir Cliente")
        print("5. Voltar ao Menu Principal")
        
        op = input("Escolha uma opção: ").strip()
        if op == "1": list_customers()
        elif op == "2": create_customer_menu()
        elif op == "3": edit_customer_menu()
        elif op == "4": delete_customer_menu()
        elif op == "5": break
        else: print("Opção inválida.")


# =====================================================================
# RESTANTE DOS MENUS DO SISTEMA
# =====================================================================

def manage_basket_menu():
    global active_basket
    if not active_basket:
        print("✗ Erro: Cadastre ou selecione um cliente para ativar um carrinho.")
        return

    while True:
        print(f"\n--- [ Menu do Carrinho de {active_basket.customer.name} ] ---")
        print("1. Adicionar Produto")
        print("2. Remover Produto")
        print("3. Visualizar Carrinho")
        print("4. Voltar ao Menu Principal")
        
        op = input("Escolha uma opção: ").strip()
        
        if op == "1":
            if not products_db:
                print("✗ Nenhum produto cadastrado no sistema.")
                continue
            
            list_products()
            try:
                p_id = int(input("\nID do produto para adicionar: "))
                if p_id not in products_db:
                    print("✗ Produto não encontrado.")
                    continue
                qty = int(input("Quantidade: "))
                
                active_basket.add_item(products_db[p_id], qty)
            except ValueError:
                print("✗ Entrada inválida!")
            except (InvalidBasketException, ProductNotAvailableException) as e:
                print(f"✗ Erro: {e}")

        elif op == "2":
            if active_basket.is_empty():
                print("O carrinho já está vazio.")
                continue
            try:
                p_id = int(input("ID do produto para remover dos itens do carrinho: "))
                active_basket.remove_item(p_id)
            except ValueError:
                print("✗ ID inválido.")

        elif op == "3":
            print("\n" + str(active_basket))

        elif op == "4":
            break
        else:
            print("Opção inválida.")


def checkout_menu():
    global active_basket
    print("\n--- [ Fechar Pedido ] ---")
    if not active_basket or active_basket.is_empty():
        print("✗ Erro: O carrinho está vazio ou não há cliente ativo.")
        return

    try:
        order_id = int(input("Digite um ID para este novo Pedido: "))
        if order_id in orders_db:
            print("✗ Erro: Já existe um pedido com este ID.")
            return

        new_order = Order(order_id, active_basket.customer, active_basket.items)
        orders_db[order_id] = new_order
        active_basket.clear()
        print(f"✓ Pedido #{order_id} gerado com sucesso!")
    except ValueError:
        print("✗ ID deve ser um número inteiro.")
    except (EmptyBasketException, InvalidOrderException) as e:
        print(f"✗ Erro ao fechar pedido: {e}")


def manage_orders_menu():
    if not orders_db:
        print("✗ Nenhum pedido gerado no sistema até o momento.")
        return

    print("\n--- [ Gerenciar Pedidos ] ---")
    for order in orders_db.values():
        print(f"Pedido #{order.id} | Cliente: {order.customer.name} | Status: {order.status.name}")

    try:
        order_id = int(input("\nDigite o ID do pedido que deseja gerenciar: "))
        if order_id not in orders_db:
            print("✗ Pedido não encontrado.")
            return

        order = orders_db[order_id]
        
        while True:
            print(f"\n--- [ Pedido #{order.id} ] ---")
            print(f"Status Atual: {order.status.name}")
            print("1. Avançar Status")
            print("2. Cancelar Pedido")
            print("3. Exibir Detalhes Completos")
            print("4. Voltar")
            
            op = input("Escolha uma opção: ").strip()
            if op == "1": order.advance_status()
            elif op == "2":
                try: order.cancel()
                except InvalidOrderException as e: print(f"✗ Erro: {e}")
            elif op == "3": print("\n" + str(order))
            elif op == "4": break
            else: print("Opção inválida.")
    except ValueError:
        print("✗ ID inválido.")


def select_active_basket_menu():
    """Permite mudar qual cliente está comprando no momento"""
    print("\n--- [ Trocar Carrinho Ativo ] ---")
    if not list_customers():
        return
    try:
        c_id = int(input("\nSelecione o ID do cliente para ativar o carrinho: "))
        if c_id in customers_db:
            global active_basket
            active_basket = Basket(customers_db[c_id])
            print(f"✓ Carrinho ativo alterado para o cliente: {customers_db[c_id].name}")
        else:
            print("✗ Cliente não encontrado.")
    except ValueError:
        print("✗ Entrada inválida.")


# =====================================================================
# LOOP PRINCIPAL
# =====================================================================

def main():
    # Traz os escopos globais para poder atualizar ao carregar
    global products_db, customers_db, orders_db, active_basket
    
    print("===============================================")
    print("      SISTEMA DE GESTÃO DE PEDIDOS (CLI)       ")
    print("===============================================")
    
    while True:
        cliente_atual = active_basket.customer.name if active_basket else "Nenhum"
        print(f"\n--- [ MENU PRINCIPAL ] (Carrinho Atual: {cliente_atual}) ---")
        print("1. Menu de Produtos (Listar/Cadastrar/Editar/Excluir)")
        print("2. Menu de Clientes (Listar/Cadastrar/Editar/Excluir)")
        print("3. Selecionar/Trocar Cliente do Carrinho")
        print("4. Gerenciar Itens do Carrinho")
        print("5. Fechar Pedido (Checkout)")
        print("6. Consultar/Alterar Status de Pedidos")
        print("7. Sair")
        
        opcao = input("Escolha uma opção: ").strip()
        
        try:
            if opcao == "1": 
                products_submenu()
                database.salvar_dados(products_db, customers_db, orders_db) # Salva alterações de produtos
            elif opcao == "2": 
                customers_submenu()
                database.salvar_dados(products_db, customers_db, orders_db) # Salva alterações de clientes
            elif opcao == "3": 
                select_active_basket_menu()
            elif opcao == "4": 
                manage_basket_menu()
            elif opcao == "5": 
                checkout_menu()
                database.salvar_dados(products_db, customers_db, orders_db) # Salva novos pedidos
            elif opcao == "6": 
                manage_orders_menu()
                database.salvar_dados(products_db, customers_db, orders_db) # Salva alterações de status
            elif opcao == "7":
                # Garante um salvamento geral ao fechar o app
                database.salvar_dados(products_db, customers_db, orders_db)
                print("\nDados salvos com sucesso!")
                print("Encerrando o sistema. Até mais!")
                break
            else:
                print("Opção inválida! Digite um número de 1 a 7.")
                
        except PaoBreadException as e:
            print(f"\n[Erro na Regra de Negócio]: {e}")
        except Exception as e:
            print(f"\n[Erro Inesperado Crítico]: {type(e).__name__} - {e}")


if __name__ == "__main__":
    main()