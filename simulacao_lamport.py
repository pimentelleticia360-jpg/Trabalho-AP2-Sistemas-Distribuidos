import sys

# Trabalho Prático AP2 - Sistemas Distribuídos
# Tarefa: Simulação de Relógios Lógicos (Algoritmo de Lamport)

class Processo:
    def __init__(self, id_processo):
        self.id = id_processo
        self.relogio = 0 # Inicializa relógio lógico com 0

    def evento_interno(self):
        """
        Regra 1: Antes de executar um evento, incrementa L_i = L_i + 1
        """
        self.relogio += 1
        print(f"[{self.id}] Evento Interno. Relógio: {self.relogio}")

    def enviar_mensagem(self, destinatario_id):
        """
        Regra 1: Incrementa o relógio.
        Regra 2 (Envio): Inclui o timestamp atual na mensagem.
        """
        self.relogio += 1
        timestamp_envio = self.relogio
        print(f"[{self.id}] Enviando msg para {destinatario_id}. Timestamp enviado: {timestamp_envio} (Local: {self.relogio})")
        return timestamp_envio

    def receber_mensagem(self, remetente_id, timestamp_recebido):
        """
        Regra 2 (Recebimento):
        1. Ajusta o relógio: L_j = max(L_j, t)
        2. Aplica Regra 1: Incrementa L_j
        """
        print(f"[{self.id}] Recebeu de {remetente_id} (Ts: {timestamp_recebido}). Relógio antes: {self.relogio}", end="")
        
        # Ajuste pelo Max
        self.relogio = max(self.relogio, timestamp_recebido)
        # Incremento obrigatório
        self.relogio += 1
        
        print(f" -> Ajustado para: {self.relogio}")

def rodar_simulacao():
    print("--- Início da Simulação de Lamport ---\n")

    # Instanciando os processos
    p1 = Processo("P1")
    p2 = Processo("P2")
    p3 = Processo("P3")

    # Sequência exata solicitada no enunciado:
    
    # 1. P1: Evento interno.
    p1.evento_interno() 

    # 2. P2: Envia mensagem para P3.
    msg_p2_p3 = p2.enviar_mensagem("P3")

    # 3. P3: Recebe mensagem de P2.
    p3.receber_mensagem("P2", msg_p2_p3)

    # 4. P1: Envia mensagem para P2.
    msg_p1_p2 = p1.enviar_mensagem("P2")

    # 5. P3: Evento interno.
    p3.evento_interno()

    # 6. P2: Recebe mensagem de P1.
    p2.receber_mensagem("P1", msg_p1_p2)

    # 7. P2: Envia mensagem para P1.
    msg_p2_p1 = p2.enviar_mensagem("P1")

    # 8. P1: Recebe mensagem de P2.
    p1.receber_mensagem("P2", msg_p2_p1)

    print("\n--- Estado Final dos Relógios ---")
    print(f"P1: {p1.relogio} | P2: {p2.relogio} | P3: {p3.relogio}")

if __name__ == "__main__":
    rodar_simulacao()