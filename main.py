# main.py
# Responsabilidade: Loop principal que coordena a execução do AGV.
# Integra percepção, decisão e simulação em um loop contínuo.

from simulador import Simulador
import time
import pygame

def main():
    """
    Função principal que executa o loop do AGV.
    """
    simulador = Simulador()
    simulador.inicializar_ambiente()

    while True:
        # Tratamento de eventos para interação manual
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    simulador.mover_frente()
                elif event.key == pygame.K_LEFT:
                    simulador.virar_esquerda()
                elif event.key == pygame.K_RIGHT:
                    simulador.virar_direita()
                elif event.key == pygame.K_SPACE:
                    pass  # Parar
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Clique esquerdo
                    x, y = pygame.mouse.get_pos()
                    if x < simulador.largura_simulacao:
                        grid_x = x // simulador.tamanho_celula
                        grid_y = y // simulador.tamanho_celula
                        simulador.adicionar_ou_alterar_seta(grid_x, grid_y)
                        # Verificar se a seta foi adicionada na posição atual do AGV
                        pos_atual = (simulador.posicao_robo[0], simulador.posicao_robo[1])
                        if pos_atual in simulador.setas:
                            seta = {'direcao': simulador.setas[pos_atual], 'confianca': 1.0}
                            nova_direcao = simulador.decidir_direcao(simulador.direcao, seta)
                            simulador.direcao = nova_direcao
                            print(f"Direção atualizada imediatamente para {nova_direcao}")

        # 3. Mover o AGV para frente na direção atual
        simulador.mover_frente()

        # 1. Detectar seta na posição atual (após mover)
        seta = simulador.detectar_seta_local()

        # 2. Decidir nova direção baseada na seta
        nova_direcao = simulador.decidir_direcao(simulador.direcao, seta)
        simulador.direcao = nova_direcao

        simulador.atualizar_tela(direcao_detectada=seta['direcao'], acao=f"direcao: {nova_direcao}", confianca=seta['confianca'])

        # Adicionar log
        log_msg = f"Pos: {simulador.posicao_robo} -> Seta: {seta['direcao']} ({seta['confianca']:.2f}) -> Dir: {nova_direcao}"
        simulador.adicionar_log(log_msg)

        # Logs no terminal
        print(f"Posição AGV: {simulador.posicao_robo}, Direção: {simulador.direcao}")
        print(f"Seta detectada: {seta['direcao']}")
        print(f"Confiança: {seta['confianca']:.2f}")
        print(f"Nova direção: {nova_direcao}")
        print("-" * 40)

        time.sleep(2)  # Pausa para visualização e adição de setas

if __name__ == "__main__":
    main()

if __name__ == "__main__":
    main()