# tests/test_percepcao.py
import pytest
import cv2
import numpy as np
from percepcao import detectar_seta, detectar_seta_orb, processar_imagem

def test_processar_imagem():
    """Testa o processamento básico de imagem."""
    # Criar imagem mock
    imagem = np.zeros((100, 100, 3), dtype=np.uint8)
    cv2.rectangle(imagem, (10, 10), (90, 90), (255, 255, 255), -1)
    processada = processar_imagem(imagem)
    assert processada.shape == (100, 100)
    assert processada.dtype == np.uint8

def test_detectar_seta_sem_templates():
    """Testa detectar_seta quando não há templates."""
    imagem = np.zeros((100, 100, 3), dtype=np.uint8)
    resultado = detectar_seta(imagem)
    assert resultado['direcao'] is None
    assert resultado['confianca'] == 0.0

def test_detectar_seta_orb_sem_features():
    """Testa detectar_seta_orb com imagem sem features."""
    imagem = np.zeros((100, 100, 3), dtype=np.uint8)
    templates = {'frente': np.zeros((50, 50), dtype=np.uint8)}
    resultado = detectar_seta_orb(imagem, templates)
    assert resultado['direcao'] is None
    assert resultado['confianca'] == 0.0