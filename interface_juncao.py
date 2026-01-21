import customtkinter as ctk
from tkinter import filedialog, messagebox
import os
from logica_juncao import unir_lista_pdfs

class AppMergePDF(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Unificador de PDFs - GCO")
        self.geometry("500x650")
        self.arquivos_selecionados = []

        self.label = ctk.CTkLabel(self, text="Unificar PDFs", font=("Arial", 20, "bold"))
        self.label.pack(pady=20)

        self.instrucoes = ctk.CTkLabel(
            self,
            text="Clique no botão abaixo para selecionar os arquivos.\nEles serão unidos na ordem em que forem listados.",
            font=("Arial", 12),
            text_color="gray"
        )
        self.instrucoes.pack(pady=5)

        self.btn_anexar = ctk.CTkButton(self, text="Selecionar PDFs", command=self.selecionar_arquivos)
        self.btn_anexar.pack(pady=10)

        self.lista_txt = ctk.CTkTextbox(self, width=400, height=180)
        self.lista_txt.pack(pady=10)
        self.lista_txt.configure(state="disabled")

        self.btn_converter = ctk.CTkButton(self, text="Unir e Salvar em Downloads",
                                          fg_color="#27ae60", hover_color="#1e8449",
                                          command=self.processar)
        self.btn_converter.pack(pady=10)

        self.btn_limpar = ctk.CTkButton(self, text="Limpar Lista", fg_color="#e74c3c",
                                       hover_color="#c0392b", command=self.limpar)
        self.btn_limpar.pack(pady=5)

    def selecionar_arquivos(self):
        arquivos = filedialog.askopenfilenames(title="Selecione os arquivos", filetypes=[("PDF", "*.pdf")])
        if arquivos:
            self.arquivos_selecionados.extend(arquivos)
            self.atualizar_visualizacao()

    def atualizar_visualizacao(self):
        self.lista_txt.configure(state="normal")
        self.lista_txt.delete("1.0", "end")
        for arq in self.arquivos_selecionados:
            self.lista_txt.insert("end", f"📄 {os.path.basename(arq)}\n")
        self.lista_txt.configure(state="disabled")

    def limpar(self):
        self.arquivos_selecionados = []
        self.atualizar_visualizacao()

    def processar(self):
        if not self.arquivos_selecionados:
            messagebox.showwarning("Aviso", "Nenhum arquivo selecionado!")
            return

        try:
            resultado = unir_lista_pdfs(self.arquivos_selecionados)
            messagebox.showinfo("Sucesso", f"PDF gerado com sucesso em:\n{resultado}")
            self.limpar()
        except Exception as e:
            messagebox.showerror("Erro", f"Falha ao converter: {e}")

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    app = AppMergePDF()
    app.mainloop()