"""
Sistema de Gerenciamento de Chamados de Suporte Técnico
Projeto acadêmico - Estruturas de Dados

Estruturas utilizadas:
1. Lista (list): cadastro geral e consulta dos chamados.
2. Fila (collections.deque): atendimento por ordem de chegada (FIFO).
3. Fila de prioridade (heapq): atendimento por nível de urgência.

Observação: os chamados atendidos por uma modalidade são marcados como
"Em atendimento". As entradas antigas que permanecerem na outra estrutura
são ignoradas quando encontradas (remoção preguiçosa / lazy deletion).
"""

from collections import deque
import heapq


class SistemaChamados:
    PRIORIDADES = {
        "alta": 1,
        "media": 2,
        "média": 2,
        "baixa": 3
    }

    def __init__(self):
        self.chamados = []                 # Lista: registro geral
        self.fila_chegada = deque()        # Fila: ordem de chegada
        self.fila_prioridade = []          # Heap: menor número = maior prioridade
        self.proximo_id = 1

    def cadastrar_chamado(self, funcionario, descricao, prioridade):
        prioridade = prioridade.lower().strip()
        if prioridade not in self.PRIORIDADES:
            print("Prioridade inválida. Use alta, media ou baixa.")
            return

        chamado = {
            "id": self.proximo_id,
            "funcionario": funcionario.strip(),
            "descricao": descricao.strip(),
            "prioridade": "Média" if prioridade in ("media", "média") else prioridade.capitalize(),
            "nivel_prioridade": self.PRIORIDADES[prioridade],
            "status": "Pendente"
        }

        # Estrutura 1: lista guarda todos os registros.
        self.chamados.append(chamado)

        # Estrutura 2: fila mantém a ordem em que os chamados chegaram.
        self.fila_chegada.append(chamado["id"])

        # Estrutura 3: heap organiza pelo nível de urgência e, em empate, chegada.
        heapq.heappush(
            self.fila_prioridade,
            (chamado["nivel_prioridade"], chamado["id"])
        )

        self.proximo_id += 1
        print(f"\nChamado #{chamado['id']} cadastrado com sucesso!")

    def buscar_por_id(self, chamado_id):
        # Busca sequencial na lista: O(n).
        for chamado in self.chamados:
            if chamado["id"] == chamado_id:
                return chamado
        return None

    def listar_chamados(self, apenas_pendentes=False):
        if not self.chamados:
            print("\nNenhum chamado cadastrado.")
            return

        registros = [
            c for c in self.chamados
            if not apenas_pendentes or c["status"] == "Pendente"
        ]

        if not registros:
            print("\nNão há chamados pendentes.")
            return

        print("\n" + "-" * 82)
        print(f"{'ID':<5} {'Funcionário':<18} {'Prioridade':<12} {'Status':<18} Descrição")
        print("-" * 82)
        for c in registros:
            print(
                f"{c['id']:<5} {c['funcionario'][:17]:<18} "
                f"{c['prioridade']:<12} {c['status']:<18} {c['descricao']}"
            )
        print("-" * 82)

    def atender_por_chegada(self):
        # Fila FIFO: remove do início até encontrar um chamado ainda pendente.
        while self.fila_chegada:
            chamado_id = self.fila_chegada.popleft()
            chamado = self.buscar_por_id(chamado_id)
            if chamado and chamado["status"] == "Pendente":
                chamado["status"] = "Em atendimento"
                print("\nAtendimento iniciado (ordem de chegada):")
                self.exibir_chamado(chamado)
                return
        print("\nNão existem chamados pendentes na fila por ordem de chegada.")

    def atender_por_prioridade(self):
        # Heap: retira o item de maior urgência (menor valor numérico).
        while self.fila_prioridade:
            _, chamado_id = heapq.heappop(self.fila_prioridade)
            chamado = self.buscar_por_id(chamado_id)
            if chamado and chamado["status"] == "Pendente":
                chamado["status"] = "Em atendimento"
                print("\nAtendimento iniciado (maior prioridade):")
                self.exibir_chamado(chamado)
                return
        print("\nNão existem chamados pendentes na fila de prioridade.")

    @staticmethod
    def exibir_chamado(chamado):
        print(f"ID: {chamado['id']}")
        print(f"Funcionário: {chamado['funcionario']}")
        print(f"Problema: {chamado['descricao']}")
        print(f"Prioridade: {chamado['prioridade']}")
        print(f"Status: {chamado['status']}")

    def finalizar_chamado(self, chamado_id):
        chamado = self.buscar_por_id(chamado_id)
        if not chamado:
            print("\nChamado não encontrado.")
        elif chamado["status"] != "Em atendimento":
            print("\nSó é possível finalizar um chamado que esteja em atendimento.")
        else:
            chamado["status"] = "Concluído"
            print(f"\nChamado #{chamado_id} finalizado com sucesso!")

    def mostrar_resumo(self):
        total = len(self.chamados)
        pendentes = sum(c["status"] == "Pendente" for c in self.chamados)
        atendimento = sum(c["status"] == "Em atendimento" for c in self.chamados)
        concluidos = sum(c["status"] == "Concluído" for c in self.chamados)
        print("\n===== RESUMO DO SISTEMA =====")
        print(f"Total de chamados: {total}")
        print(f"Pendentes: {pendentes}")
        print(f"Em atendimento: {atendimento}")
        print(f"Concluídos: {concluidos}")


def ler_prioridade():
    while True:
        valor = input("Prioridade (alta/media/baixa): ").strip().lower()
        if valor in ("alta", "media", "média", "baixa"):
            return valor
        print("Opção inválida. Digite alta, media ou baixa.")


def executar():
    sistema = SistemaChamados()

    while True:
        print("\n" + "=" * 48)
        print(" SISTEMA DE GERENCIAMENTO DE CHAMADOS")
        print("=" * 48)
        print("1 - Cadastrar chamado")
        print("2 - Listar todos os chamados")
        print("3 - Listar chamados pendentes")
        print("4 - Atender por ordem de chegada (Fila)")
        print("5 - Atender por prioridade (Heap)")
        print("6 - Finalizar chamado")
        print("7 - Mostrar resumo")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            funcionario = input("Nome do funcionário: ").strip()
            descricao = input("Descrição do problema: ").strip()
            if not funcionario or not descricao:
                print("Nome e descrição são obrigatórios.")
                continue
            prioridade = ler_prioridade()
            sistema.cadastrar_chamado(funcionario, descricao, prioridade)

        elif opcao == "2":
            sistema.listar_chamados()

        elif opcao == "3":
            sistema.listar_chamados(apenas_pendentes=True)

        elif opcao == "4":
            sistema.atender_por_chegada()

        elif opcao == "5":
            sistema.atender_por_prioridade()

        elif opcao == "6":
            try:
                chamado_id = int(input("Informe o ID do chamado: "))
                sistema.finalizar_chamado(chamado_id)
            except ValueError:
                print("Digite um número de identificação válido.")

        elif opcao == "7":
            sistema.mostrar_resumo()

        elif opcao == "0":
            print("\nSistema encerrado. Até mais!")
            break

        else:
            print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":
    executar()
