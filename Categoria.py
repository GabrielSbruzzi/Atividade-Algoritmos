from abc import ABC, abstractmethod
class Categoria:
    def __init__(self, id, nome):
        self.id = id
        self.nome = nome

class Produto(ABC):
    def __init__(self, modelo, cor, preco, categoria):
        self.modelo = modelo
        self.cor = cor
        self.preco = preco
        self.categoria = categoria

    def getInformacoes(self):
        return (f"Modelo: {self.modelo}, Cor: {self.cor}, "
                f"Preço: R${self.preco:.2f}, Categoria: {self.categoria.nome}")

    @abstractmethod
    def cadastrar(self):
        pass

class Desktop(Produto):
    def __init__(self, modelo, cor, preco, categoria, potencia_da_fonte):
        super().__init__(modelo, cor, preco, categoria)
        self._potencia_da_fonte = potencia_da_fonte

    @property
    def potencia_da_fonte(self):
        return self._potencia_da_fonte

    @potencia_da_fonte.setter
    def potencia_da_fonte(self, valor):
        if valor > 0:
            self._potencia_da_fonte = valor
        else:
            print("Potência da fonte deve ser um valor positivo.")

    def getInformacoes(self):
        info_base = super().getInformacoes()
        return f"{info_base}, Potência da Fonte: {self._potencia_da_fonte}W"

    def cadastrar(self):
        print(f"Desktop '{self.modelo}' cadastrado com sucesso.")

class Notebook(Produto):
    def __init__(self, modelo, cor, preco, categoria, tempo_de_bateria):
        super().__init__(modelo, cor, preco, categoria)
        self.__tempo_de_bateria = tempo_de_bateria

    @property
    def tempo_de_bateria(self):
        return self.__tempo_de_bateria

    @tempo_de_bateria.setter
    def tempo_de_bateria(self, valor):
        if valor > 0:
            self.__tempo_de_bateria = valor
        else:
            print("Tempo de bateria deve ser um valor positivo.")
    
    def getInformacoes(self):
        info_base = super().getInformacoes()
        return f"{info_base}, Tempo de Bateria: {self.__tempo_de_bateria}h"

    def cadastrar(self):
        print(f"Notebook '{self.modelo}' cadastrado com sucesso.")

