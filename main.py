import tkinter as tk
import customtkinter as ctk
from tkinter import messagebox
import sys
import requests

# Define o tema padrão do CustomTkinter
# As opções são "System", "Dark" e "Light"
ctk.set_appearance_mode("Dark")

# Define a cor principal dos widgets
# As opções são "blue", "green" ou "dark-blue"
ctk.set_default_color_theme("blue")

class ConversorApp(ctk.CTk):
    def exit_app(self):
        if messagebox.askyesno("Confirmação", "Tem certeza que deseja sair?"):
            self.destroy()
            sys.exit()
            
    def menu_bar(self):
        self.menu_bar = tk.Menu(self)
        menu_arquivo = tk.Menu(self.menu_bar, tearoff=0)
        menu_arquivo.add_command(label="Sair",command=self.exit_app)
        self.menu_bar.add_cascade(label="Opções",menu=menu_arquivo)
        self.config(menu=self.menu_bar, )
        
    def __init__(self):
        super().__init__()
        
        # Váriaveis de cotação
        self.conversao = ctk.StringVar(value="USD")
        
        # Configurações da Janela
        self.title("ConversorApp")
        self.geometry("350x300")
        self.resizable(False, False)
    
        # Criação do Frame Principal
        # -- Frame principal centralizado --
        self.frame_principal = ctk.CTkFrame(self)
        self.frame_principal.pack(expand=True, fill="both")
        # Configurações para Centralizar o Conteúdo
        self.frame_principal.grid_columnconfigure(0, weight=1)
        
        # Criação dos Widgets:
        # Label para mostrar a cotação atual
        self.label_cotacao = ctk.CTkLabel(self.frame_principal, text="Buscando cotação...", font=("Helvetica", 14, "bold"), text_color="white")
        self.label_cotacao.grid(row=0, column=0, padx=5, pady=(20, 5))
        
        # -- Conversão do Real -- #
        self.valor_real = ctk.CTkLabel(self.frame_principal, text="Digite um valor em Real (BRL):", font=("Helvetica", 13, "bold"))
        self.valor_real.grid(row=1, column=0, padx=5, pady=(20,0))
        
        self.entrada_real = ctk.CTkEntry(self.frame_principal, placeholder_text="BRL:", border_width=1, font=("Helvetica", 10))
        self.entrada_real.grid(row=2, column=0, padx=5, pady=5)
        
        self.opcao_frame = ctk.CTkFrame(self.frame_principal, fg_color="transparent")
        self.opcao_frame.grid(row=3, column=0, sticky="ew", padx=(50,0))
        self.opcao_dolar = ctk.CTkRadioButton(self.opcao_frame, text="Dólar", variable=self.conversao, value="USD", command=self.conversao_geral, border_width_checked=2, border_width_unchecked=1, fg_color="#1f6aa5", radiobutton_width=12, radiobutton_height=12, hover_color="#1f6aa5")
        self.opcao_dolar.grid(row=0, column=0)
        self.opcao_euro = ctk.CTkRadioButton(self.opcao_frame, text="Euro", variable=self.conversao, value="EUR", command=self.conversao_geral, border_width_checked=2, border_width_unchecked=1, fg_color="#1f6aa5", radiobutton_width=12, radiobutton_height=12, hover_color="#1f6aa5")
        self.opcao_euro.grid(row=0, column=1)
        self.opcao_btc = ctk.CTkRadioButton(self.opcao_frame, text="Bitcoin", variable=self.conversao, value="BTC", command=self.conversao_geral, border_width_checked=2, border_width_unchecked=1, fg_color="#1f6aa5", radiobutton_width=12, radiobutton_height=12, hover_color="#1f6aa5")
        self.opcao_btc.grid(row=0, column=2)
        
        self.botao_converter = ctk.CTkButton(self.frame_principal, text="Converter", command=self.conversao_geral, font=("Helvetica", 12, "bold"), corner_radius=20)
        self.botao_converter.grid(row=4, column=0, padx=10,pady=10)
        
        self.frame_resultado = ctk.CTkFrame(self.frame_principal, fg_color="transparent")
        self.frame_resultado.grid(row=5, column=0)
        self.resultado_conversao = ctk.CTkLabel(self.frame_resultado, text="", font=("Helvetica", 12, "bold"))
        self.resultado_conversao.grid(row=0, column=0, pady=5)
        self.resultado = ctk.CTkLabel(self.frame_resultado, text="", font=("Helvetica", 12))
        self.resultado.grid(row=0, column=1, pady=5)
        
        # Bind de Teclas
        # '<Return>': O nome técnico para tecla Enter
        # '.bind()': Função para bindar as teclas
        # O 'lambda event:' é um "adaptador" que ignora o argumento 'event'
        # que o Tkinter passa, permitindo que nossa função de conversão seja
        # chamada sem argumentos.
        
        # Conecta o campo de entrada do dólar ao evento de pressionar Enter

        self.entrada_real.bind("<Return>", lambda event: self.conversao_geral())
        
        self.buscar_cotacao()
        self.menu_bar()
        
    def buscar_cotacao(self):
        try: 
            url = "https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL,BTC-BRL"
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            self.cotacao_dolar = float(data['USDBRL']['bid'])
            self.cotacao_euro = float(data['EURBRL']['bid'])
            self.cotacao_btc = float(data['BTCBRL']['bid'])
            self.label_cotacao.configure(text=f"Cotações Online:\n1 USD = {self.cotacao_dolar:.2f} R$\n1 EUR = {self.cotacao_euro:.2f} R$\n1 BTC = {self.cotacao_btc:.2f} R$"
)
        except Exception as e:
            self.label_cotacao.configure(text="Erro ao buscar cotação. Usando valores fixos.")
            self.cotacao_dolar = 5.25
            self.cotacao_euro = 6.00
            self.cotacao_btc = 190000.00
        
    def conversao_geral(self):
        try:
            moeda = self.conversao.get()
            valor_real = float(self.entrada_real.get())
            
            if moeda == "USD":
                resultado = valor_real / self.cotacao_dolar
                self.resultado_conversao.configure(text="Conversão: ")
                self.resultado.configure(text=f"{resultado:.2f}$ (Dólares)")
            elif moeda == "EUR":
                resultado = valor_real / self.cotacao_euro
                self.resultado_conversao.configure(text="Conversão: ")
                self.resultado.configure(text=f"{resultado:.2f}€ (Euros)")
            elif moeda == "BTC":
                resultado = valor_real / self.cotacao_btc
                self.resultado_conversao.configure(text="Conversão: ")
                self.resultado.configure(text=f"{resultado:.2f}₿ (Bitcoins)")
        except ValueError:
            self.resultado.configure(text="Erro! Digite um valor válido.")
        
# Bloco principal de execução 
if __name__ == "__main__":
    app = ConversorApp()
    app.mainloop()
        