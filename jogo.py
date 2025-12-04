import tkinter as tk
from tkinter import messagebox
from tkinter import simpledialog
import math
import random

root = tk.Tk()
root.title("Jogo da Velha Matemática")
root.resizable(False, False) 

jogador_atual = "X"
tabuleiro = [""] * 9
botoes = []
resposta_correta = 0 
casa_clicada = -1 
jogo_ativo = False 

campo_texto = tk.Entry(
    root, 
    font=('Arial', 16), 
    bd=5, 
    relief=tk.SUNKEN, 
    justify='center',
    fg='blue'
)
campo_texto.grid(row=0, column=0, columnspan=3, padx=5, pady=5, sticky="nsew") 


def verificar_vitoria(tab):
    combinacoes = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8), 
        (0, 3, 6), (1, 4, 7), (2, 5, 8), 
        (0, 4, 8), (2, 4, 6)             
    ]
    
    for a, b, c in combinacoes:
        if tab[a] == tab[b] == tab[c] and tab[a] != '':
            return True, tab[a]
            
    if '' not in tab:
        return True, "Empate"
        
    return False, None

def aplicar_jogada(i):
    global jogador_atual, jogo_ativo
    
    if tabuleiro[i] != '':
        return

    tabuleiro[i] = jogador_atual
    botoes[i].config(text=jogador_atual, state=tk.DISABLED, 
                     bg='#ADD8E6' if jogador_atual == 'X' else '#FFB6C1') 

    venceu, vencedor = verificar_vitoria(tabuleiro)
    
    if venceu:
        jogo_ativo = False
        if vencedor == "Empate":
            messagebox.showinfo("Fim de Jogo", "Empate!")
        else:
            messagebox.showinfo("Fim de Jogo", f"🎉 Parabéns! O jogador {vencedor} VENCEU!")
        
        for btn in botoes:
            btn.config(state=tk.DISABLED)
            
    else:
        jogador_atual = 'O' if jogador_atual == 'X' else 'X'
        campo_texto.delete(0, tk.END)
        campo_texto.insert(0, f"Vez de: {jogador_atual}")

def gerar_pergunta():
    global resposta_correta
    operacoes = ['+', '-', '*', '/']
    operacao = random.choice(operacoes)
    
    num1 = random.randint(1, 15)
    num2 = random.randint(1, 15)
    
    if operacao == '/':
        num2 = random.randint(1, 10)
        num1 = num1 * num2  
        resposta_correta = num1 // num2
    elif operacao == '-':
        if num2 > num1:
            num1, num2 = num2, num1
        resposta_correta = num1 - num2
    elif operacao == '*':
        resposta_correta = num1 * num2
    elif operacao == '+':
        resposta_correta = num1 + num2
    
    return f"{num1} {operacao} {num2} = ?"

def clicar_casa(i):
    global casa_clicada, jogador_atual
    
    if not jogo_ativo:
        messagebox.showerror("Erro", "Clique em 'Reiniciar' para começar um novo jogo.")
        return

    if tabuleiro[i] == '':
        
        pergunta = gerar_pergunta()
        casa_clicada = i 
        
        resposta_usuario_str = simpledialog.askstring("❓ Responda antes de Jogar", pergunta)
        
        if resposta_usuario_str is not None:
            try:
                resposta_usuario = float(resposta_usuario_str)
                
                if abs(resposta_usuario - resposta_correta) < 0.001:
                    campo_texto.insert(0, "✅ Correto!")
                    aplicar_jogada(casa_clicada)
                else:
                    campo_texto.delete(0, tk.END)
                    campo_texto.insert(0, f"❌ Incorreto! A resposta era {resposta_correta}. Vez de: {jogador_atual}")
                    
            except ValueError:
                campo_texto.delete(0, tk.END)
                campo_texto.insert(0, "Resposta inválida. Vez de: {jogador_atual}")
                
        campo_texto.delete(0, tk.END)
        campo_texto.insert(0, f"Vez de: {jogador_atual}")

def iniciar_jogo():
    global jogador_atual, tabuleiro, jogo_ativo
    
    campo_texto.delete(0, tk.END)
    
    jogador_atual = "X"
    tabuleiro = [""] * 9
    jogo_ativo = True
    for i in range(9):
        botoes[i].config(text="", state=tk.NORMAL, bg='lightgray')
    
    campo_texto.insert(0, f"Vez de: {jogador_atual}")



estilo_tabuleiro = {'font': ('Arial', 24, 'bold'), 'bd': 5, 'width': 5, 'height': 2, 'bg': 'lightgray'}

for i in range(9):
    linha = (i // 3) + 1 
    coluna = i % 3      
    btn = tk.Button(root, 
                    text="", 
                    **estilo_tabuleiro, 
                    command=lambda i=i: clicar_casa(i))
    
    btn.grid(row=linha, column=coluna, sticky="nsew", padx=2, pady=2)
    botoes.append(btn)

btn_reiniciar = tk.Button(root, text="Reiniciar", font=('Arial', 12), command=iniciar_jogo)
btn_reiniciar.grid(row=4, column=0, columnspan=3, sticky="nsew", padx=2, pady=2)   

for i in range(3):
    root.grid_columnconfigure(i, weight=1)
for i in range(1, 4):
    root.grid_rowconfigure(i, weight=1)
    
iniciar_jogo()

root.mainloop()