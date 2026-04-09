# Simulação AGV

Projeto para simular um AGV (Automated Guided Vehicle) em Python.

## Estrutura
- `percepcao.py`: Detecção de setas usando OpenCV.
- `decisao.py`: Lógica de decisão com máquina de estados.
- `simulador.py`: Ambiente 2D com Pygame, mapa e setas.
- `main.py`: Loop principal integrado.
- `tests/`: Testes unitários com pytest.

## Cenário de Simulação
- **Mapa**: Caminho definido com obstáculos (cinza) e caminho (verde).
- **Setas**: Posicionadas em pontos específicos (azul), simulando detecção.
- **AGV**: Segue o caminho baseado nas setas detectadas.
- **Erros**: 20% chance de detecção errada, fazendo o AGV parar ou corrigir.

## Como Usar
1. Instale dependências: `pip install -r requirements.txt`
2. Execute: `python main.py`

O AGV move automaticamente, detecta setas, decide ações e reage a erros. Interface mostra mapa, AGV, setas e painel com logs.

## Testes
Execute `pytest` na raiz do projeto para rodar todos os testes. Testes cobrem:
- Detecção de direção (`test_percepcao.py`)
- Lógica de decisão (`test_decisao.py`)
- Movimentação do AGV (`test_simulador.py`)

## Melhorias
- Template matching com variações de escala/rotação.
- ORB para feature matching.
- Máquina de estados para decisões robustas.

Para testes, use `detectar_seta_orb` se preferir.