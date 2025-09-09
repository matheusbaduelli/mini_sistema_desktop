import tkinter as tk
from tkinter import ttk, simpledialog, filedialog
from app.repositories import company_repo, product_repo, order_repo
from app.ui.simple_utils import show_info, show_error
import uuid, webbrowser
import os

class OrdersFrame(ttk.Frame):
    def __init__(self, master):
        super().__init__(master, padding=10)
        self.items = []
        self._build()

    def _build(self):
        top = ttk.Frame(self)
        top.pack(fill='x')
        ttk.Label(top, text='Cliente:').pack(side='left')
        self.client_cb = ttk.Combobox(top, values=[c.get('nome') for c in company_repo.list_companies()], state='readonly', width=40)
        self.client_cb.pack(side='left', padx=6)
        ttk.Button(top, text='Refresh Clientes', command=self.refresh_clients).pack(side='left')

        mid = ttk.Frame(self)
        mid.pack(fill='x', pady=6)
        ttk.Button(mid, text='Adicionar item', command=self.add_item).pack(side='left')
        ttk.Button(mid, text='Salvar pedido', command=self.save_order).pack(side='left', padx=6)
        ttk.Button(mid, text='Gerar comprovante HTML', command=self.generate_html).pack(side='left', padx=6)

        self.tree = ttk.Treeview(self, columns=('sku','produto','qtd','preco','subtotal'), show='headings', height=8)
        for col in ('sku','produto','qtd','preco','subtotal'):
            self.tree.heading(col, text=col)
        self.tree.pack(fill='both', expand=True)

        self.total_var = tk.StringVar(value='0.00')
        ttk.Label(self, text='Total:').pack(anchor='e')
        ttk.Label(self, textvariable=self.total_var).pack(anchor='e')

    def refresh_clients(self):
        self.client_cb['values'] = [c.get('nome') for c in company_repo.list_companies()]

    def add_item(self):
        products = product_repo.list_products()
        if not products:
            show_error('Nenhum produto importado')
            return
        skus = [p.get('sku') for p in products]
        sku = simpledialog.askstring('SKU', 'Informe o SKU do produto:')
        if not sku:
            return
        prod = next((p for p in products if p.get('sku') == sku), None)
        if not prod:
            show_error('SKU não encontrado')
            return
        qtd = simpledialog.askinteger('Quantidade', 'Informe a quantidade', minvalue=1)
        if not qtd:
            return
        subtotal = qtd * float(prod.get('preco_unit'))
        item = {'sku': prod.get('sku'), 'produto': prod.get('produto'), 'qtd': qtd, 'preco': prod.get('preco_unit'), 'subtotal': subtotal}
        self.items.append(item)
        self.tree.insert('', 'end', values=(item['sku'], item['produto'], item['qtd'], item['preco'], item['subtotal']))
        self._recalc_total()

    def _recalc_total(self):
        total = sum(i['subtotal'] for i in self.items)
        self.total_var.set(f'{total:.2f}')

    def save_order(self):
        client_name = self.client_cb.get()
        if not client_name:
            show_error('Selecione um cliente')
            return
        if len(self.items) < 1:
            show_error('Adicione ao menos 1 item')
            return
        # find company
        company = next((c for c in company_repo.list_companies() if c.get('nome') == client_name), None)
        if not company:
            show_error('Cliente selecionado inválido')
            return
        order = {
            'id': str(uuid.uuid4()),
            'cliente': company,
            'items': self.items,
            'total': sum(i['subtotal'] for i in self.items)
        }
        order_repo.add_order(order)
        show_info('Pedido salvo')
        self.items = []
        for i in self.tree.get_children():
            self.tree.delete(i)
        self._recalc_total()

    def generate_html(self):
        orders = order_repo.list_orders()
        if not orders:
            show_error('Nenhum pedido salvo')
            return
        last = orders[-1]
        html = ['<html><head><meta charset="utf-8"><title>Pedido</title></head><body>']
        html.append(f"<h2>Pedido: {last.get('id')}</h2>")
        cli = last.get('cliente',{})
        html.append('<h3>Cliente</h3>')
        html.append(f"<p>{cli.get('nome')} - {cli.get('cpf_cnpj')}</p>")
        html.append('<h3>Itens</h3>')
        html.append('<table border=1 cellpadding=4 cellspacing=0><tr><th>SKU</th><th>Produto</th><th>Qtd</th><th>Preço</th><th>Subtotal</th></tr>')
        for it in last.get('items',[]):
            html.append(f"<tr><td>{it['sku']}</td><td>{it['produto']}</td><td>{it['qtd']}</td><td>{it['preco']}</td><td>{it['subtotal']}</td></tr>")
        html.append(f"</table><h3>Total: {last.get('total'):.2f}</h3>")
        html.append('</body></html>')
        out = os.path.join(os.getcwd(), 'pedido_recebido.html')
        with open(out, 'w', encoding='utf-8') as f:
            f.write('\n'.join(html))
        webbrowser.open('file://' + out)
        show_info('Comprovante gerado (pedido_recebido.html)')
