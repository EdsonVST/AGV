# decisao.py
# Responsabilidade: Implementar a lógica de decisão do AGV baseada na percepção.
# Usa máquina de estados simples para tomar decisões robustas.

class DecisorAGV:
    def __init__(self):
        self.estado = "parado"  # Estados: "parado", "seguindo", "virando"
        self.direcao_anterior = None
        self.contador_baixa_confianca = 0

    def decidir_acao(self, direcao_detectada, confianca):
        """
        Decide a ação baseada na direção detectada e confiança.
        Entrada: direcao ("esquerda", "direita", "frente", "incerto"), confianca (0-1)
        Saída: ação ("virar_esquerda", "virar_direita", "seguir_frente", "parar")
        """
        # Threshold de confiança
        threshold_alto = 0.7
        threshold_baixo = 0.3

        if confianca >= threshold_alto:
            # Confiança alta: agir baseado na direção
            self.contador_baixa_confianca = 0
            if direcao_detectada == "esquerda":
                self.estado = "virando"
                return "virar_esquerda"
            elif direcao_detectada == "direita":
                self.estado = "virando"
                return "virar_direita"
            elif direcao_detectada == "frente":
                self.estado = "seguindo"
                return "seguir_frente"
            else:
                self.estado = "parado"
                return "parar"
        elif confianca >= threshold_baixo:
            # Confiança média: manter estado anterior se possível
            if self.estado == "seguindo" and direcao_detectada == "frente":
                return "seguir_frente"
            elif self.estado == "virando" and direcao_detectada in ["esquerda", "direita"]:
                return f"virar_{direcao_detectada}"
            else:
                self.estado = "parado"
                return "parar"
        else:
            # Confiança baixa: incrementar contador e parar após algumas tentativas
            self.contador_baixa_confianca += 1
            if self.contador_baixa_confianca > 3:
                self.estado = "parado"
                return "parar"
            else:
                # Tentar manter ação anterior se estado for "seguindo"
                if self.estado == "seguindo":
                    return "seguir_frente"
                else:
                    return "parar"

    def reset(self):
        """
        Reseta o estado do decisor.
        """
        self.estado = "parado"
        self.direcao_anterior = None
        self.contador_baixa_confianca = 0

# Função compatível com código antigo (para integração)
def decidir_acao(percepcao):
    """
    Função wrapper para compatibilidade. Assume percepção como lista ou dicionário.
    """
    decisor = DecisorAGV()
    if isinstance(percepcao, dict) and 'direcao' in percepcao:
        return decisor.decidir_acao(percepcao['direcao'], percepcao.get('confianca', 0.0))
    elif isinstance(percepcao, list) and percepcao:
        # Assumir primeira direção com confiança alta
        direcao = percepcao[0] if percepcao[0] != 'incerto' else 'incerto'
        return decisor.decidir_acao(direcao, 0.8)  # Confiança assumida
    else:
        return decisor.decidir_acao('incerto', 0.0)

def avaliar_risco(percepcao):
    """
    Avalia riscos no ambiente (ex: obstáculos).
    Retorna True se houver risco, False caso contrário.
    """
    # Placeholder: Implementar avaliação de risco
    return False