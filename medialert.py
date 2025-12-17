"""
MediAlert - Sistema de Lembretes de Medicamentos
Autora: Rosa Maria de Oliveira Neves
Projeto Integrador - Laboratório de Programação (EAD)
Ano: 2025
Licença: MIT
"""

from datetime import datetime
import time
import os

# === ESTRUTURA DE DADOS ===
medicamentos = []
proximo_id = 1

# === FUNÇÕES PRINCIPAIS ===
def cadastrar_medicamento():
    """Cadastra um novo medicamento"""
    global proximo_id
    
    print("\n" + "="*40)
    print("📝 CADASTRAR NOVO MEDICAMENTO")
    print("="*40)
    
    nome = input("Nome do medicamento: ")
    dosagem = input("Dosagem (ex: 500mg, 10ml): ")
    quantidade = int(input("Quantidade por dose: "))
    
    # Cadastrar horários
    horarios = []
    print("\n💊 Cadastro de Horários (digite 'fim' para terminar):")
    while True:
        horario = input("Horário (formato HH:MM): ")
        if horario.lower() == 'fim':
            break
        horarios.append(horario)
    
    observacoes = input("Observações: ")
    
    # Criar dicionário do medicamento
    medicamento = {
        "id": proximo_id,
        "nome": nome,
        "dosagem": dosagem,
        "horarios": horarios,
        "quantidade": quantidade,
        "observacoes": observacoes
    }
    
    # Adicionar à lista
    medicamentos.append(medicamento)
    proximo_id += 1
    
    print(f"\n✅ Medicamento '{nome}' cadastrado com sucesso!")
    input("Pressione Enter para continuar...")

def listar_medicamentos():
    """Lista todos os medicamentos cadastrados"""
    print("\n" + "="*40)
    print("📋 MEDICAMENTOS CADASTRADOS")
    print("="*40)
    
    if not medicamentos:
        print("Nenhum medicamento cadastrado.")
        return
    
    for med in medicamentos:
        print(f"\n🔸 ID: {med['id']}")
        print(f"   Nome: {med['nome']}")
        print(f"   Dosagem: {med['dosagem']}")
        print(f"   Horários: {', '.join(med['horarios'])}")
        print(f"   Quantidade: {med['quantidade']} comprimido(s)")
        if med['observacoes']:
            print(f"   Observações: {med['observacoes']}")
    
    input("\nPressione Enter para continuar...")

def verificar_alertas():
    """Verifica se há algum medicamento para tomar no momento atual"""
    hora_atual = datetime.now().strftime("%H:%M")
    
    print(f"\n⏰ Verificando alertas... ({hora_atual})")
    
    alertas_encontrados = False
    
    for med in medicamentos:
        for horario in med['horarios']:
            if horario == hora_atual:
                print(f"\n🚨 🚨 🚨 ALERTA! 🚨 🚨 🚨")
                print(f"💊 Hora de tomar: {med['nome']}")
                print(f"📏 Dosagem: {med['dosagem']}")
                print(f"🔢 Quantidade: {med['quantidade']} comprimido(s)")
                if med['observacoes']:
                    print(f"📝 Observações: {med['observacoes']}")
                print("🚨 🚨 🚨 🚨 🚨 🚨 🚨 🚨")
                alertas_encontrados = True
    
    if not alertas_encontrados:
        print("✅ Nenhum alerta no momento.")
    
    input("\nPressione Enter para continuar...")

def menu_principal():
    """Menu principal do sistema"""
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')  # Limpa a tela
        
        print("🎯" + "="*50)
        print("          MEDIALERT - LEMBRETES DE MEDICAMENTOS")
        print("="*50)
        print("\n1 - 📝 Cadastrar Medicamento")
        print("2 - 📋 Listar Medicamentos")
        print("3 - ⏰ Verificar Alertas Agora")
        print("4 - 🔄 Verificar Alertas Automático")
        print("5 - 🚪 Sair")
        
        opcao = input("\nEscolha uma opção: ")
        
        if opcao == "1":
            cadastrar_medicamento()
        elif opcao == "2":
            listar_medicamentos()
        elif opcao == "3":
            verificar_alertas()
        elif opcao == "4":
            modo_alertas_automatico()
        elif opcao == "5":
            print("\nObrigado por usar o MediAlert! 💊")
            break
        else:
            print("Opção inválida! Tente novamente.")
            input("Pressione Enter para continuar...")

def modo_alertas_automatico():
    """Modo que fica verificando alertas automaticamente"""
    print("\n🔔 MODO ALERTAS AUTOMÁTICO")
    print("O sistema verificará alertas a cada minuto.")
    print("Pressione Ctrl+C para voltar ao menu.")
    
    try:
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            verificar_alertas()
            print(f"\n⏳ Próxima verificação em 60 segundos...")
            time.sleep(60)  # Espera 60 segundos
    except KeyboardInterrupt:
        print("\n\nVoltando ao menu principal...")

# === PROGRAMA PRINCIPAL ===
if __name__ == "__main__":
    # Dados de exemplo para teste
    medicamentos.append({
        "id": 1,
        "nome": "Vitamina C",
        "dosagem": "500mg",
        "horarios": ["08:00", "22:00"],
        "quantidade": 1,
        "observacoes": "Tomar com água"
    })
    

    menu_principal()
