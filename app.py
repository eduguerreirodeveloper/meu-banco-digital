import tkinter as tk #biblioteca de interface 
from tkinter import messagebox #janelas de notificacao

janela = tk.Tk() #cria a janela
janela.title("Banco Santo André")
janela.geometry("350x500") #largura x altura da janela

saldo = 0.0

label_valor = tk.Label(janela, text="Valor:") #tk.Label cria um rotulo - janela diz onde vai aparecer o texto e text = "valor" guarda o rotulo dentro da variavel
label_valor.pack(pady=5)#.pack mostra o componente na tela e pady5 coloca espaço vertical de 5 em cima e 5 embaixo

entry_valor = tk.Entry(janela)# tk.Entry é o campo onde o usuario digita - janela diz que pertence a janela principal - entry_valor guarda o valor digitado na variavel 
entry_valor.pack(pady=5)

def depositar():
    global saldo
    try:
        valor = float(entry_valor.get())
    except ValueError:
        messagebox.showerror("Erro", "Digite um número válido")
        return

    if valor <= 0:
        messagebox.showerror("Erro", "Digite um valor maior que zero")
    else:
        saldo += valor
        messagebox.showinfo(
            "Sucesso",
            f"Depósito realizado!\nSaldo: R$ {saldo:.2f}"
        )
        entry_valor.delete(0, tk.END)

