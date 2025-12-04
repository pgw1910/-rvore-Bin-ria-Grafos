
# CLASSE ÁRVORE BINÁRIA


class No:
    def __init__(self, valor):
        self.valor = valor
        self.esq = None
        self.dir = None

class ArvoreBinaria:
    def __init__(self):
        self.raiz = None

    def inserir(self, valor):
        if self.raiz is None:
            self.raiz = No(valor)
        else:
            self._inserir(self.raiz, valor)

    def _inserir(self, atual, valor):
        if valor < atual.valor:
            if atual.esq is None:
                atual.esq = No(valor)
            else:
                self._inserir(atual.esq, valor)
        else:
            if atual.dir is None:
                atual.dir = No(valor)
            else:
                self._inserir(atual.dir, valor)

    def buscar(self, valor):
        return self._buscar(self.raiz, valor)

    def _buscar(self, atual, valor):
        if atual is None:
            return False
        if valor == atual.valor:
            return True
        if valor < atual.valor:
            return self._buscar(atual.esq, valor)
        else:
            return self._buscar(atual.dir, valor)

    def maior(self):
        atual = self.raiz
        if atual is None:
            return None
        while atual.dir is not None:
            atual = atual.dir
        return atual.valor

    def menor(self):
        atual = self.raiz
        if atual is None:
            return None
        while atual.esq is not None:
            atual = atual.esq
        return atual.valor

    def imprimir(self):
        self._imprimir(self.raiz)
        print()

    def _imprimir(self, atual):
        if atual:
            self._imprimir(atual.esq)
            print(atual.valor, end=" ")
            self._imprimir(atual.dir)


# CLASSE GRAFO


class Grafo:
    def __init__(self):
        self.grafo = {}

    def adicionar_vertice(self, v):
        if v not in self.grafo:
            self.grafo[v] = []

    def adicionar_aresta(self, a, b):
        self.adicionar_vertice(a)
        self.adicionar_vertice(b)
        self.grafo[a].append(b)
        self.grafo[b].append(a)  # não direcionado

    def adicionar_arco(self, a, b):
        self.adicionar_vertice(a)
        self.adicionar_vertice(b)
        self.grafo[a].append(b)  # direcionado

    def buscar_aresta(self, a, b):
        if a in self.grafo and b in self.grafo[a]:
            return True
        return False

    def imprimir(self):
        for v in self.grafo:
            print(f"{v} -> {self.grafo[v]}")


# MENU DO PROGRAMA


def menu_arvore():
    arvore = ArvoreBinaria()

    while True:
        print("\n==== MENU ÁRVORE BINÁRIA ====")
        print("1. Inserir Nó")
        print("2. Buscar Valor")
        print("3. Maior Valor")
        print("4. Menor Valor")
        print("5. Imprimir Árvore")
        print("6. Voltar ao Menu Principal")

        opc = input("Escolha: ")

        if opc == "1":
            valor = int(input("Valor: "))
            arvore.inserir(valor)

        elif opc == "2":
            valor = int(input("Buscar valor: "))
            if arvore.buscar(valor):
                print("Valor encontrado!")
            else:
                print("Valor não existe na árvore.")

        elif opc == "3":
            print("Maior valor:", arvore.maior())

        elif opc == "4":
            print("Menor valor:", arvore.menor())

        elif opc == "5":
            print("Árvore em ordem:")
            arvore.imprimir()

        elif opc == "6":
            return

        else:
            print("Opção inválida.")

def menu_grafo():
    grafo = Grafo()

    while True:
        print("\n==== MENU GRAFO ====")
        print("1. Adicionar Aresta")
        print("2. Adicionar Arco")
        print("3. Buscar Aresta/Arco")
        print("4. Imprimir Grafo")
        print("5. Voltar ao Menu Principal")

        opc = input("Escolha: ")

        if opc == "1":
            a = input("Vértice A: ")
            b = input("Vértice B: ")
            grafo.adicionar_aresta(a, b)

        elif opc == "2":
            a = input("Origem: ")
            b = input("Destino: ")
            grafo.adicionar_arco(a, b)

        elif opc == "3":
            a = input("Origem: ")
            b = input("Destino: ")
            if grafo.buscar_aresta(a, b):
                print("Existe ligação entre os nós.")
            else:
                print("Não existe ligação.")

        elif opc == "4":
            grafo.imprimir()

        elif opc == "5":
            return

        else:
            print("Opção inválida.")

def menu_principal():
    while True:
        print("\n===== MENU PRINCIPAL =====")
        print("1. Árvore Binária")
        print("2. Grafos")
        print("3. Sair")

        opc = input("Escolha: ")

        if opc == "1":
            menu_arvore()

        elif opc == "2":
            menu_grafo()

        elif opc == "3":
            print("Finalizando o programa...")
            break

        else:
            print("Opção inválida.")


# EXECUÇÃO

menu_principal()
