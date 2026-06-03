import json
import os
from product import Product
from customer import Customer
from order_item import OrderItem
from order import Order
from order_status import OrderStatus

# Caminhos dos arquivos de dados
PRODUCTS_FILE = "produtos.json"
CUSTOMERS_FILE = "clientes.json"
ORDERS_FILE = "pedidos.json"

def salvar_dados(products_db, customers_db, orders_db):
    """Salva todos os bancos de dados em memória para arquivos JSON."""
    
    # 1. Serializar Produtos
    produtos_data = {
        str(p_id): {
            "name": p.name,
            "description": p.description,
            "price": p.price,
            "available": p.available
        }
        for p_id, p in products_db.items()
    }
    with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
        json.dump(produtos_data, f, indent=4, ensure_ascii=False)

    # 2. Serializar Clientes
    clientes_data = {
        str(c_id): {
            "name": c.name,
            "email": c.email,
            "password": c._User__password,  
            "phone": c.phone,
            "address": c.address
        }
        for c_id, c in customers_db.items()
    }
    with open(CUSTOMERS_FILE, "w", encoding="utf-8") as f:
        json.dump(clientes_data, f, indent=4, ensure_ascii=False)

    # 3. Serializar Pedidos
    pedidos_data = {}
    for o_id, order in orders_db.items():
        itens_data = [
            {
                "product_id": item.product.id,
                "quantity": item.quantity
            }
            for item in order.items
        ]
        pedidos_data[str(o_id)] = {
            "customer_id": order.customer.id,
            "status": order.status.name,
            "items": itens_data
        }
    with open(ORDERS_FILE, "w", encoding="utf-8") as f:
        json.dump(pedidos_data, f, indent=4, ensure_ascii=False)


def carregar_dados():
    """Carrega os dados dos arquivos JSON e reconstrói os dicionários de objetos."""
    products_db = {}
    customers_db = {}
    orders_db = {}

    # 1. Carregar Produtos
    if os.path.exists(PRODUCTS_FILE):
        with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
            try:
                dados = json.load(f)
                for p_id_str, p_info in dados.items():
                    p_id = int(p_id_str)
                    p = Product(p_id, p_info["name"], p_info["description"], p_info["price"])
                    p.available = p_info["available"]
                    products_db[p_id] = p
            except json.JSONDecodeError:
                print("⚠️ Arquivo de produtos corrompido. Iniciando vazio.")

    # 2. Carregar Clientes
    if os.path.exists(CUSTOMERS_FILE):
        with open(CUSTOMERS_FILE, "r", encoding="utf-8") as f:
            try:
                dados = json.load(f)
                for c_id_str, c_info in dados.items():
                    c_id = int(c_id_str)
                    c = Customer(
                        c_id, 
                        c_info["name"], 
                        c_info["email"], 
                        c_info["password"], 
                        c_info["phone"], 
                        c_info["address"]
                    )
                    customers_db[c_id] = c
            except json.JSONDecodeError:
                print("⚠️ Arquivo de clientes corrompido. Iniciando vazio.")

    # 3. Carregar Pedidos (Requer que produtos e clientes já tenham sido carregados)
    if os.path.exists(ORDERS_FILE):
        with open(ORDERS_FILE, "r", encoding="utf-8") as f:
            try:
                dados = json.load(f)
                for o_id_str, o_info in dados.items():
                    o_id = int(o_id_str)
                    customer_id = o_info["customer_id"]
                    
                    # Garante que o cliente ainda existe no sistema
                    if customer_id not in customers_db:
                        continue
                    
                    customer = customers_db[customer_id]
                    
                    # Reconstrói a lista de OrderItem
                    order_items = []
                    for item_info in o_info["items"]:
                        p_id = item_info["product_id"]
                        if p_id in products_db:
                            order_items.append(OrderItem(products_db[p_id], item_info["quantity"]))
                    
                    if not order_items:
                        continue # Pula pedidos que ficaram sem nenhum item válido
                        
                    order = Order(o_id, customer, order_items)
                    
                    # Força o status original salvo no JSON
                    status_name = o_info["status"]
                    order._status = OrderStatus[status_name]
                    
                    orders_db[o_id] = order
            except json.JSONDecodeError:
                print("⚠️ Arquivo de pedidos corrompido. Iniciando vazio.")

    return products_db, customers_db, orders_db