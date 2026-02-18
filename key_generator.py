import os
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# Função que gera a senha do CLP baseada na NS da máquina
def generate_key(ns):
    key = int(ns * 125 + 67891)  # Exemplo de fórmula para gerar a chave
    return key

# Função que cria uma pasta com o número de série da máquina com arquivo da senha gerada e arquivo de log
def create_folder(ns, key):
    nome_pasta = f"SK_NS_{ns}"
    nome_arquivo_senha = "sk.dat"
    caminho_completo_senha = os.path.join(nome_pasta, nome_arquivo_senha)
    nome_arquivo_log = f"ultima chave gerada NS {ns}.txt"
    caminho_completo_log = os.path.join(nome_pasta, nome_arquivo_log)
    os.makedirs(nome_pasta, exist_ok=True)
    with open(caminho_completo_senha, "w", encoding="utf-8") as arquivo:
        arquivo.write("<RSLOGIX 5000 UTF-8 ENCODED SOURCE KEY FILE - FIRST LINE MUST NOT BE A SOURCE KEY!>\n")
        arquivo.write(f"{key}\n")
        arquivo.write("    Protecao_RSLogix\n")
    now = datetime.now()
    datetime_string = now.strftime("%d/%m/%Y %H:%M:%S")
    with open(caminho_completo_log, "w", encoding="utf-8") as arquivo:
        arquivo.write("Log de Geração de Chave\n")
        arquivo.write("-----------------------\n")
        arquivo.write(f"NS: {ns}\n")
        arquivo.write(f"Chave de acesso: {key}\n")
        arquivo.write(f"Gerado em: {datetime_string}\n")

# Função que será chamada ao clicar no botão
def processar_numero():
    try:
        # Obtém o valor do campo e converte para número
        ns = int(entry_num.get())
        key = generate_key(ns)
        create_folder(ns, key)
        result = messagebox.showinfo("Sucesso", f"NS da máquina: {ns}\nSenha gerada: {key}")
        if result == "ok":
            app.destroy()  # Fecha a janela após mostrar a mensagem de sucesso
    except ValueError:
        # Mostra erro se não for um número válido
        messagebox.showerror("Erro", "Por favor, insira um número válido.")

# Criar a janela principal
app = tk.Tk()
app.title("Gerador de senha do CLP")
app.geometry("350x150")

# Rótulo (Label)
label = tk.Label(app, text="Digite a NS da máquina:")
label.pack(pady=10)

# Campo de entrada (Entry)
entry_num = tk.Entry(app)
entry_num.pack(pady=5)
entry_num.config(fg="red", font=(None, 20, "bold"), justify="center")

# Botão (Button)
botao = tk.Button(app, text="Gerar Senha", command=processar_numero)
botao.pack(pady=15)

# Iniciar a janela
app.mainloop()