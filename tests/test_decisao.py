# tests/test_decisao.py
import pytest
from decisao import DecisorAGV, decidir_acao

def test_decisor_inicial():
    """Testa estado inicial do decisor."""
    decisor = DecisorAGV()
    assert decisor.estado == "parado"
    assert decisor.contador_baixa_confianca == 0

def test_decidir_acao_alta_confianca():
    """Testa decisão com alta confiança."""
    decisor = DecisorAGV()
    acao = decisor.decidir_acao("esquerda", 0.8)
    assert acao == "virar_esquerda"
    assert decisor.estado == "virando"

def test_decidir_acao_baixa_confianca():
    """Testa decisão com baixa confiança."""
    decisor = DecisorAGV()
    acao = decisor.decidir_acao("esquerda", 0.2)
    assert acao == "parar"
    # Após algumas vezes
    for _ in range(3):
        acao = decisor.decidir_acao("esquerda", 0.2)
    assert acao == "parar"

def test_decidir_acao_incerto():
    """Testa decisão com direção incerta."""
    decisor = DecisorAGV()
    acao = decisor.decidir_acao("incerto", 0.1)
    assert acao == "parar"

def test_funcao_decidir_acao_compatibilidade():
    """Testa função wrapper decidir_acao."""
    acao = decidir_acao({"direcao": "frente", "confianca": 0.9})
    assert acao == "seguir_frente"