import tkinter  as tk
import pandas as pd

# Funcionalidades
tarefas =[]
#Adicionar Tarefa
def adicionar():
    tarefa = display.get()

    if tarefa:
        tarefas.append({
            "tarefa": tarefa,
            "status": "pendente"
        })

        lista.insert(tk.END, tarefa)
        display.delete(0, tk.END)

#Concluir Tarefa
def concluir():
    indice_selecionado = lista.curselection()
    if indice_selecionado:
        indice = indice_selecionado[0]
        if tarefas[indice]["status"] == "pendente":
            tarefas[indice]["status"] = "concluida"
            lista.delete(indice)
            lista.insert(indice, f'✓ {tarefas[indice]["tarefa"]}')
        else:
            print("Já concluida!")

#Excluir Tarefa
def excluir():
    indice_selecionado = lista.curselection()
    if indice_selecionado:
        indice = indice_selecionado[0]
        tarefas.pop(indice)
        lista.delete(indice)
        
#Limpar Tarefas
def limpar():
    tarefas.clear()
    lista.delete(0,tk.END)

#Salvar Tarefas
def salvar():
    df_tarefas = pd.DataFrame(tarefas)
    df_tarefas.to_csv("tarefas.csv",index=False)



# Interface (Tkinter)
janela_todolist = tk.Tk()
janela_todolist.title("To Do List")


#Config display
config_display ={
       "width" : 16,
       "font" : ("Arial",20)
}


#Display
display = tk.Entry(janela_todolist,**config_display)


#Config ListBox
config_listbox = {
    "width":30,
    "height":10,
    "font": "Arial"
}

#ListBox
global lista 
lista = tk.Listbox(janela_todolist,**config_listbox)

# Pegando dados salvos em tarefas.csv
try:
    df = pd.read_csv("tarefas.csv")

    tarefas = df.to_dict("records")

    for item in tarefas:
        if item["status"] == "concluida":
            lista.insert(tk.END, f'✓ {item["tarefa"]}')
        else:
            lista.insert(tk.END, item["tarefa"])

except FileNotFoundError:
    pass



#Config botão
config_botao = {
    "width" : 8,
    "height": 2,
    "font" :"Arial"
}

#Botões
botao_adicionar = tk.Button(
    janela_todolist,
    text = "Adicionar",
    **config_botao,
    command = adicionar
)

botao_excluir = tk.Button(
    janela_todolist,
    text = "Excluir",
    **config_botao,
    command = excluir
)

botao_salvar = tk.Button(
    janela_todolist,
    text = "Salvar",
    **config_botao,
    command= salvar
)

botao_limpar = tk.Button(
    janela_todolist,
    text = "Limpar",
    **config_botao,
    command = limpar

)

botao_concluir = tk.Button(
    janela_todolist,
    text= "Concluir",
    **config_botao,
    command = concluir
)



botao_adicionar.grid(row=2, column=1)
botao_excluir.grid(row=2, column=2)
botao_limpar.grid(row=2, column=3)
botao_salvar.grid(row=2, column=4)
botao_concluir.grid(row=3,column=2,columnspan=2)
display.grid(row=0, column=1,columnspan=8)
lista.grid(row=1,column=1,columnspan=8)


janela_todolist.resizable(False,False)

# Janela para iniciar

janela_todolist.mainloop()