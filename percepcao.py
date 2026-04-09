# percepcao.py
# Responsabilidade: Detectar setas no ambiente simulado usando OpenCV.
# Funções para processamento de imagem e detecção de setas com template matching e ORB.

import cv2
import numpy as np
import os

# Caminhos para templates (assumindo que há imagens de setas em uma pasta 'templates')
TEMPLATES_DIR = 'templates'  # Pasta com seta_esquerda.png, seta_direita.png, etc.

def carregar_templates():
    """
    Carrega templates de setas da pasta especificada.
    Retorna um dicionário com direções como chaves e imagens como valores.
    """
    templates = {}
    if os.path.exists(TEMPLATES_DIR):
        for file in os.listdir(TEMPLATES_DIR):
            if file.endswith('.png'):
                direcao = file.split('.')[0].replace('seta_', '')
                templates[direcao] = cv2.imread(os.path.join(TEMPLATES_DIR, file), 0)  # Grayscale
    return templates

def detectar_seta(imagem):
    """
    Detecta a direção da seta na imagem usando template matching melhorado.
    Suporta pequenas variações de escala e rotação.
    Retorna um dicionário com 'direcao' e 'confianca' (0 a 1).
    """
    templates = carregar_templates()
    if not templates:
        return {'direcao': None, 'confianca': 0.0}

    gray = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)
    melhor_direcao = None
    melhor_confianca = 0.0

    for direcao, template in templates.items():
        # Testar diferentes escalas (0.8 a 1.2)
        for scale in np.linspace(0.8, 1.2, 5):
            resized_template = cv2.resize(template, None, fx=scale, fy=scale, interpolation=cv2.INTER_LINEAR)
            if resized_template.shape[0] > gray.shape[0] or resized_template.shape[1] > gray.shape[1]:
                continue

            # Testar rotações (-10 a 10 graus)
            for angle in range(-10, 11, 5):
                rotated_template = rotacionar_imagem(resized_template, angle)
                if rotated_template.shape[0] > gray.shape[0] or rotated_template.shape[1] > gray.shape[1]:
                    continue

                res = cv2.matchTemplate(gray, rotated_template, cv2.TM_CCOEFF_NORMED)
                _, max_val, _, _ = cv2.minMaxLoc(res)
                if max_val > melhor_confianca:
                    melhor_confianca = max_val
                    melhor_direcao = direcao

    return {'direcao': melhor_direcao, 'confianca': melhor_confianca}

def rotacionar_imagem(imagem, angulo):
    """
    Rotaciona uma imagem por um ângulo dado.
    """
    (h, w) = imagem.shape[:2]
    centro = (w / 2, h / 2)
    M = cv2.getRotationMatrix2D(centro, angulo, 1.0)
    rotated = cv2.warpAffine(imagem, M, (w, h))
    return rotated

def detectar_seta_orb(imagem, templates):
    """
    Alternativa usando ORB para feature matching (mais robusto a variações).
    Retorna dicionário com direção e confiança baseada em matches.
    """
    orb = cv2.ORB_create()
    kp1, des1 = orb.detectAndCompute(imagem, None)
    if des1 is None:
        return {'direcao': None, 'confianca': 0.0}

    bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    melhor_direcao = None
    melhor_confianca = 0.0

    for direcao, template in templates.items():
        kp2, des2 = orb.detectAndCompute(template, None)
        if des2 is None:
            continue
        matches = bf.match(des1, des2)
        matches = sorted(matches, key=lambda x: x.distance)
        # Confiança baseada no número de bons matches (distância < threshold)
        bons_matches = [m for m in matches if m.distance < 50]
        confianca = len(bons_matches) / max(len(kp1), len(kp2)) if bons_matches else 0.0
        if confianca > melhor_confianca:
            melhor_confianca = confianca
            melhor_direcao = direcao

    return {'direcao': melhor_direcao, 'confianca': melhor_confianca}

def processar_imagem(imagem):
    """
    Processa a imagem para facilitar a detecção (ex: converter para grayscale, aplicar filtros).
    """
    gray = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)
    # Aplicar blur para reduzir ruído
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    return blurred