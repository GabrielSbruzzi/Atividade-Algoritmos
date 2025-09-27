from PyQt5.QtWidgets import *
from Categoria import Categoria
from desktop import Desktop
from notebook import Notebook
import sys
class App(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cadastro de Produtos")

        self.categorias = [Categoria(1, "Eletrônicos"), Categoria(2, "Informática")]

        layout = QVBoxLayout()

        self.tipo = QComboBox()
        self.tipo.addItems(["Desktop", "Notebook"])
        layout.addWidget(QLabel("Tipo Produto:"))
        layout.addWidget(self.tipo)

        self.modelo = QLineEdit()
        layout.addWidget(QLabel("Modelo:"))
        layout.addWidget(self.modelo)

        self.cor = QLineEdit()
        layout.addWidget(QLabel("Cor:"))
        layout.addWidget(self.cor)

        self.preco = QLineEdit()
        layout.addWidget(QLabel("Preço:"))
        layout.addWidget(self.preco)

        self.categoria = QComboBox()
        self.categoria.addItems([c.nome for c in self.categorias])
        layout.addWidget(QLabel("Categoria:"))
        layout.addWidget(self.categoria)

        self.extra = QLineEdit()
        layout.addWidget(QLabel("Potência da Fonte / Tempo de Bateria:"))
        layout.addWidget(self.extra)

        self.btn = QPushButton("Cadastrar")
        self.btn.clicked.connect(self.cadastrar)
        layout.addWidget(self.btn)

        self.resultado = QTextEdit()
        self.resultado.setReadOnly(True)
        layout.addWidget(self.resultado)

        self.setLayout(layout)

    def cadastrar(self):
        modelo = self.modelo.text()
        cor = self.cor.text()
        preco = float(self.preco.text())  # sem validação
        categoria_nome = self.categoria.currentText()
        extra = self.extra.text()

        categoria = next(c for c in self.categorias if c.nome == categoria_nome)

        if self.tipo.currentText() == "Desktop":
            produto = Desktop(modelo, cor, preco, categoria, extra)
        else:
            produto = Notebook(modelo, cor, preco, categoria, extra)

        produto.cadastrar()
        self.resultado.append(produto.getInformacoes())

        self.modelo.clear()
        self.cor.clear()
        self.preco.clear()
        self.extra.clear()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = App()
    janela.show()
    sys.exit(app.exec_())