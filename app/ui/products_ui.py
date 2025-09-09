import tkinter as tk
from tkinter import ttk, filedialog
from app.services.product_import import import_products_from_excel
from app.repositories import product_repo
from app.ui.simple_utils import show_info, show_error

class ProductsFrame(ttk.Frame):
    def __init__(self, master):
        super().__init__(master, padding=10)
        self.tree = None
        self.search_var = tk.StringVar()
        self._build()

    def _build(self):
        search_frame = ttk.Frame(self)
        search_frame.pack(fill='x', pady=4)
        ttk.Label(search_frame, text='Buscar por Nome ou SKU:').pack(side='left')
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=30)
        search_entry.pack(side='left', padx=4)
        ttk.Button(search_frame, text='Buscar', command=self.load_list).pack(side='left', padx=4)

        btns = ttk.Frame(self)
        btns.pack(fill='x')
        ttk.Button(btns, text='Importar Excel...', command=self.import_excel).pack(side='left')
        ttk.Button(btns, text='Atualizar', command=self.load_list).pack(side='left', padx=6)

        self.tree = ttk.Treeview(self, columns=('sku','produto','preco','unidade','estoque'), show='headings', height=10)
        for col in ('sku','produto','preco','unidade','estoque'):
            self.tree.heading(col, text=col)
        self.tree.pack(fill='both', expand=True)
        self.load_list()

    def import_excel(self):
        path = filedialog.askopenfilename(filetypes=[('Excel files','*.xlsx;*.xls')])
        if not path:
            return
        try:
            products = import_products_from_excel(path)
            product_repo.save_products(products)
            show_info(f'{len(products)} produtos importados')
            self.load_list()
        except Exception as e:
            show_error(str(e))

    def load_list(self):
        search = self.search_var.get().strip().lower()
        for i in self.tree.get_children():
            self.tree.delete(i)
        for p in product_repo.list_products():
            nome = str(p.get('produto', '')).lower()
            sku = str(p.get('sku', '')).lower()
            if search and search not in nome and search not in sku:
                continue
            self.tree.insert('', 'end', values=(p.get('sku'), p.get('produto'), p.get('preco_unit'), p.get('unidade'), p.get('estoque')))
