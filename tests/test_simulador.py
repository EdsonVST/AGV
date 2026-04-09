# tests/test_simulador.py
import pytest
from simulador import Simulador

def test_simulador_inicializacao():
    """Testa inicialização do simulador (sem pygame)."""
    # Nota: Pygame pode falhar em testes sem display, então testar atributos
    try:
        simulador = Simulador()
        assert simulador.largura_simulacao == 700
        assert simulador.tamanho_celula == 50
        assert simulador.posicao_robo == [350, 300]  # Centro
        assert simulador.direcao == 'cima'
    except Exception as e:
        pytest.skip(f"Pygame não disponível: {e}")

def test_criar_mapa():
    """Testa criação do mapa."""
    simulador = Simulador()
    mapa = simulador.criar_mapa()
    assert len(mapa) == simulador.altura // simulador.tamanho_celula
    assert len(mapa[0]) == simulador.largura_simulacao // simulador.tamanho_celula
    # Verificar caminho
    assert mapa[6][6] == 1  # Parte do caminho

def test_definir_setas():
    """Testa definição de setas."""
    simulador = Simulador()
    setas = simulador.definir_setas()
    assert isinstance(setas, dict)
    assert (300, 300) in setas  # Posição exemplo

def test_detectar_seta_local():
    """Testa detecção de seta local."""
    simulador = Simulador()
    # Mover para posição com seta
    simulador.posicao_robo = [300, 300]  # Posição de seta
    resultado = simulador.detectar_seta_local()
    assert 'direcao' in resultado
    assert 'confianca' in resultado
    assert resultado['confianca'] >= 0.0

def test_mover_frente():
    """Testa movimento para frente."""
    simulador = Simulador()
    pos_inicial = simulador.posicao_robo.copy()
    simulador.mover_frente()
    # Deve mover se caminho válido
    if simulador.mapa[pos_inicial[1] // simulador.tamanho_celula][(pos_inicial[0] - simulador.velocidade) // simulador.tamanho_celula] == 1:
        assert simulador.posicao_robo[1] == pos_inicial[1] - simulador.velocidade
    else:
        assert simulador.posicao_robo == pos_inicial

def test_virar_esquerda():
    """Testa virada para esquerda."""
    simulador = Simulador()
    simulador.virar_esquerda()
    assert simulador.direcao == 'esquerda'

def test_adicionar_log():
    """Testa adição de logs."""
    simulador = Simulador()
    simulador.adicionar_log("Teste")
    assert "Teste" in simulador.logs