import tkinter as tk
from tkinter import ttk
from app.ui.companies_ui import CompaniesFrame
from app.ui.products_ui import ProductsFrame
from app.ui.orders_ui import OrdersFrame

def main():
    root = tk.Tk()
    root.title('Mini-Sistema Desktop - Cadastro e Vendas')
    nb = ttk.Notebook(root)
    nb.pack(fill='both', expand=True)
    nb.add(CompaniesFrame(nb), text='Empresas')
    nb.add(ProductsFrame(nb), text='Produtos')
    nb.add(OrdersFrame(nb), text='Pedidos')
    root.mainloop()

if __name__ == '__main__':
    main()
