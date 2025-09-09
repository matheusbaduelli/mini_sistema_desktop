import tkinter as tk
from tkinter import ttk
import uuid
from app.ui.simple_utils import show_info, show_error
from app.services import validators
from app.repositories import company_repo
from app.services.brasil_api import lookup_cep
import requests

class CompaniesFrame(ttk.Frame):
    def __init__(self, master):
        super().__init__(master, padding=10)
        self.tree = None
        self._build()

    def _build(self):
        frm = ttk.Frame(self)
        frm.pack(fill='x', pady=4)
        # form fields
        labels = ['Nome','CPF/CNPJ','CEP','Logradouro','Número','Bairro','Cidade','UF','E-mail','Telefone']
        self.vars = {lbl: tk.StringVar() for lbl in labels}
        row = 0
        for i, lbl in enumerate(labels):
            ttk.Label(frm, text=lbl).grid(row=row, column=0, sticky='w')
            entry = ttk.Entry(frm, textvariable=self.vars[lbl], width=40)
            entry.grid(row=row, column=1, sticky='w')
            if lbl == 'CEP':
                entry.bind('<FocusOut>', self.on_cep_focus_out)
            row += 1

        btns = ttk.Frame(self)
        btns.pack(fill='x', pady=6)
        ttk.Button(btns, text='Salvar', command=self.save).pack(side='left')
        ttk.Button(btns, text='Excluir selecionado', command=self.delete_selected).pack(side='left', padx=6)
        ttk.Button(btns, text='Atualizar lista', command=self.load_list).pack(side='left', padx=6)

        
        self.tree = ttk.Treeview(self, columns=('id','nome','cpf_cnpj','cidade'), show='headings', height=8)
        for col in ('id','nome','cpf_cnpj','cidade'):
            self.tree.heading(col, text=col)
        self.tree.pack(fill='both', expand=True)
        self.tree.bind('<<TreeviewSelect>>', self.on_select)
        self.load_list()
    
    def on_cep_focus_out(self, event):
        cep = self.vars['CEP'].get().strip()
        result = lookup_cep(cep)
        if result:
            self.vars['Logradouro'].set(result.get('logradouro', ''))
            self.vars['Bairro'].set(result.get('bairro', ''))
            self.vars['Cidade'].set(result.get('cidade', ''))
            self.vars['UF'].set(result.get('uf', ''))
        else:
            show_error('CEP inválido ou não encontrado')

    def load_list(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for c in company_repo.list_companies():
            self.tree.insert('', 'end', values=(c.get('id'), c.get('nome'), c.get('cpf_cnpj'), c.get('cidade')))

    def save(self):
        d = {k:v.get().strip() for k,v in self.vars.items()}
        
        if not d['Nome']:
            show_error('Nome é obrigatório')
            return
        if not (validators.is_valid_cpf(d['CPF/CNPJ']) or validators.is_valid_cnpj(d['CPF/CNPJ'])):
            show_error('CPF/CNPJ inválido')
            return
        if not validators.is_valid_email(d['E-mail']):
            show_error('Email inválido')
            return
        if not validators.is_valid_phone(d['Telefone']):
            show_error('Telefone inválido')
            return
        cid = str(uuid.uuid4())
        obj = {
            'id': cid,
            'nome': d['Nome'],
            'cpf_cnpj': d['CPF/CNPJ'],
            'cep': d['CEP'],
            'logradouro': d['Logradouro'],
            'numero': d['Número'],
            'bairro': d['Bairro'],
            'cidade': d['Cidade'],
            'uf': d['UF'],
            'email': d['E-mail'],
            'telefone': d['Telefone']
        }
        company_repo.add_company(obj)
        show_info('Empresa salva')
        self.load_list()

    def on_select(self, event):
        sel = self.tree.selection()
        if not sel: return
        item = self.tree.item(sel[0])['values']
        cid = item[0]
        for c in company_repo.list_companies():
            if c.get('id') == cid:
                # populate
                mapping = {
                    'Nome':'nome','CPF/CNPJ':'cpf_cnpj','CEP':'cep','Logradouro':'logradouro','Número':'numero',
                    'Bairro':'bairro','Cidade':'cidade','UF':'uf','E-mail':'email','Telefone':'telefone'
                }
                for k,v in mapping.items():
                    self.vars[k].set(c.get(v,''))
                break

    def delete_selected(self):
        sel = self.tree.selection()
        if not sel:
            show_error('Selecione uma empresa')
            return
        item = self.tree.item(sel[0])['values']
        cid = item[0]
        company_repo.delete_company(cid)
        show_info('Empresa excluída')
        self.load_list()
