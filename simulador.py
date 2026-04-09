# simulador.py
# Responsabilidade: Simular o ambiente 2D e a movimentação do robô.
# Gerencia o mapa, posição do robô e atualiza a simulação.

import pygame
import sys

class Simulador:
    def __init__(self, largura=900, altura=600, tamanho_celula=50):
        self.largura_total = largura  # Largura total incluindo painel
        self.altura = altura
        self.largura_simulacao = 700  # Largura da área de simulação
        self.tamanho_celula = tamanho_celula
        self.posicao_robo = [2 * self.tamanho_celula, 8 * self.tamanho_celula]  # Posição inicial no caminho inferior esquerdo
        self.direcao = 'direita'  # Direção inicial
        self.velocidade = tamanho_celula  # Movimento por célula
        pygame.init()
        self.tela = pygame.display.set_mode((self.largura_total, self.altura))
        pygame.display.set_caption("Simulação AGV")
        self.clock = pygame.time.Clock()
        self.fonte = pygame.font.SysFont('Arial', 20)
        self.fonte_titulo = pygame.font.SysFont('Arial', 24, bold=True)
        self.logs = []  # Lista para logs em tempo real
        # Mapa com caminho definido (1 = caminho, 0 = obstáculo)
        self.mapa = self.criar_mapa()
        # Setas em posições específicas
        self.setas = self.definir_setas()

    def criar_mapa(self):
        """
        Cria um mapa com todos os quadrados verdes (caminho).
        """
        mapa = [[1 for _ in range(self.largura_simulacao // self.tamanho_celula)] for _ in range(self.altura // self.tamanho_celula)]
        return mapa

    def definir_setas(self):
        """
        Define posições iniciais com setas no mapa para guiar o AGV na rota complexa.
        """
        return {
            # Vazio para adição manual
        }

    def adicionar_ou_alterar_seta(self, grid_x, grid_y):
        """
        Adiciona ou altera uma seta na posição do grid.
        Clicar esquerdo: adiciona/ciclo de direção.
        """
        if not (0 <= grid_x < len(self.mapa[0]) and 0 <= grid_y < len(self.mapa)):
            return
        if self.mapa[grid_y][grid_x] != 1:
            return  # Só em caminhos
        pos = (grid_x * self.tamanho_celula, grid_y * self.tamanho_celula)
        print(f"Clicou em grid {grid_x}, {grid_y}, pos {pos}")
        if pos in self.setas:
            current = self.setas[pos]
            if current == 'frente':
                self.setas[pos] = 'baixo'
            elif current == 'baixo':
                self.setas[pos] = 'esquerda'
            elif current == 'esquerda':
                self.setas[pos] = 'direita'
            elif current == 'direita':
                del self.setas[pos]  # Remove
        else:
            self.setas[pos] = 'frente'
        print(f"Seta em {pos}: {self.setas.get(pos, 'removida')}")

    def inicializar_ambiente(self):
        """
        Inicializa o ambiente 2D com grid e painel lateral.
        """
        self.tela.fill((255, 255, 255))  # Fundo branco
        self.desenhar_grid()
        self.desenhar_painel_lateral()

    def desenhar_grid(self):
        """
        Desenha o mapa com caminho e setas.
        """
        for y in range(len(self.mapa)):
            for x in range(len(self.mapa[0])):
                rect = pygame.Rect(x * self.tamanho_celula, y * self.tamanho_celula, self.tamanho_celula, self.tamanho_celula)
                if self.mapa[y][x] == 1:
                    pygame.draw.rect(self.tela, (200, 255, 200), rect)  # Verde para caminho
                else:
                    pygame.draw.rect(self.tela, (100, 100, 100), rect)  # Cinza para obstáculo
                pygame.draw.rect(self.tela, (0, 0, 0), rect, 1)  # Bordas
        # Desenhar setas
        for pos, direcao in self.setas.items():
            x, y = pos
            centro_x = x + self.tamanho_celula // 2
            centro_y = y + self.tamanho_celula // 2
            if direcao == 'frente':
                pygame.draw.polygon(self.tela, (0, 0, 255), [(centro_x, centro_y - 15), (centro_x - 10, centro_y + 10), (centro_x + 10, centro_y + 10)])
            elif direcao == 'esquerda':
                pygame.draw.polygon(self.tela, (0, 0, 255), [(centro_x - 15, centro_y), (centro_x + 10, centro_y - 10), (centro_x + 10, centro_y + 10)])
            elif direcao == 'direita':
                pygame.draw.polygon(self.tela, (0, 0, 255), [(centro_x + 15, centro_y), (centro_x - 10, centro_y - 10), (centro_x - 10, centro_y + 10)])
            elif direcao == 'baixo':
                pygame.draw.polygon(self.tela, (0, 0, 255), [(centro_x, centro_y + 15), (centro_x - 10, centro_y - 10), (centro_x + 10, centro_y - 10)])

    def desenhar_painel_lateral(self):
        """
        Desenha o painel lateral para logs e informações.
        """
        painel_x = self.largura_simulacao
        pygame.draw.rect(self.tela, (240, 240, 240), (painel_x, 0, self.largura_total - self.largura_simulacao, self.altura))
        pygame.draw.line(self.tela, (0, 0, 0), (painel_x, 0), (painel_x, self.altura), 2)
        # Título do painel
        titulo = self.fonte_titulo.render("Painel AGV", True, (0, 0, 0))
        self.tela.blit(titulo, (painel_x + 10, 10))

    def mover_frente(self):
        """
        Move o AGV para frente na direção atual, verificando o mapa.
        """
        x, y = self.posicao_robo
        dx, dy = 0, 0
        if self.direcao == 'cima':
            dy -= self.velocidade
        elif self.direcao == 'baixo':
            dy += self.velocidade
        elif self.direcao == 'esquerda':
            dx -= self.velocidade
        elif self.direcao == 'direita':
            dx += self.velocidade

        nova_x = x + dx
        nova_y = y + dy
        # Verificar se nova posição está no mapa e é caminho
        grid_x = nova_x // self.tamanho_celula
        grid_y = nova_y // self.tamanho_celula
        if 0 <= grid_x < len(self.mapa[0]) and 0 <= grid_y < len(self.mapa) and self.mapa[grid_y][grid_x] == 1:
            self.posicao_robo[0] = nova_x
            self.posicao_robo[1] = nova_y
        # Caso contrário, não move (simula colisão)

    def virar_esquerda(self):
        """
        Vira o AGV para a esquerda.
        """
        if self.direcao == 'cima':
            self.direcao = 'esquerda'
        elif self.direcao == 'esquerda':
            self.direcao = 'baixo'
        elif self.direcao == 'baixo':
            self.direcao = 'direita'
        elif self.direcao == 'direita':
            self.direcao = 'cima'

    def virar_direita(self):
        """
        Vira o AGV para a direita.
        """
        if self.direcao == 'cima':
            self.direcao = 'direita'
        elif self.direcao == 'direita':
            self.direcao = 'baixo'
        elif self.direcao == 'baixo':
            self.direcao = 'esquerda'
        elif self.direcao == 'esquerda':
            self.direcao = 'cima'

    def adicionar_log(self, mensagem):
        """
        Adiciona uma mensagem aos logs.
        """
        self.logs.append(mensagem)

    def limitar_posicao(self):
        """
        Limita a posição do AGV aos limites da área de simulação (backup).
        """
        self.posicao_robo[0] = max(0, min(self.posicao_robo[0], self.largura_simulacao - self.tamanho_celula))
    def atualizar_tela(self, direcao_detectada=None, acao=None, confianca=None):
        """
        Atualiza a tela com a nova posição e direção do AGV, e informações no painel.
        """
        # Área de simulação
        simulacao_rect = pygame.Rect(0, 0, self.largura_simulacao, self.altura)
        self.tela.fill((255, 255, 255), simulacao_rect)
        self.desenhar_grid()
        # Desenhar AGV como quadrado vermelho
        pygame.draw.rect(self.tela, (255, 0, 0), (self.posicao_robo[0], self.posicao_robo[1], self.tamanho_celula, self.tamanho_celula))
        # Desenhar seta para indicar direção (simples)
        centro_x = self.posicao_robo[0] + self.tamanho_celula // 2
        centro_y = self.posicao_robo[1] + self.tamanho_celula // 2
        if self.direcao == 'cima':
            pygame.draw.polygon(self.tela, (0, 0, 0), [(centro_x, centro_y - 10), (centro_x - 5, centro_y + 5), (centro_x + 5, centro_y + 5)])
        elif self.direcao == 'baixo':
            pygame.draw.polygon(self.tela, (0, 0, 0), [(centro_x, centro_y + 10), (centro_x - 5, centro_y - 5), (centro_x + 5, centro_y - 5)])
        elif self.direcao == 'esquerda':
            pygame.draw.polygon(self.tela, (0, 0, 0), [(centro_x - 10, centro_y), (centro_x + 5, centro_y - 5), (centro_x + 5, centro_y + 5)])
        elif self.direcao == 'direita':
            pygame.draw.polygon(self.tela, (0, 0, 0), [(centro_x + 10, centro_y), (centro_x - 5, centro_y - 5), (centro_x - 5, centro_y + 5)])

        # Painel lateral
        self.desenhar_painel_lateral()
        painel_x = self.largura_simulacao + 10
        y_offset = 50
        if direcao_detectada:
            texto = self.fonte.render(f"Direção: {direcao_detectada}", True, (0, 0, 0))
            self.tela.blit(texto, (painel_x, y_offset))
            y_offset += 30
        if acao:
            texto = self.fonte.render(f"Ação: {acao}", True, (0, 0, 0))
            self.tela.blit(texto, (painel_x, y_offset))
            y_offset += 30
        if confianca is not None:
            texto = self.fonte.render(f"Confiança: {confianca:.2f}", True, (0, 0, 0))
            self.tela.blit(texto, (painel_x, y_offset))
            y_offset += 30
        # Logs
        texto_logs = self.fonte.render("Logs:", True, (0, 0, 0))
        self.tela.blit(texto_logs, (painel_x, y_offset))
        y_offset += 30
        for log in self.logs[-5:]:  # Últimas 5 entradas
            texto = self.fonte.render(log, True, (0, 0, 0))
            self.tela.blit(texto, (painel_x, y_offset))
            y_offset += 25

        pygame.display.flip()

    def decidir_direcao(self, agv_direcao, seta):
        """
        Decide a nova direção do AGV baseada na seta detectada.
        As setas indicam direções absolutas:
        - 'frente' → direção 'cima'
        - 'esquerda' → direção 'esquerda'
        - 'direita' → direção 'direita'
        - 'baixo' → direção 'baixo'
        Se confiança < 0.8, manter direção anterior.
        """
        if seta['confianca'] < 0.8:
            return agv_direcao  # Manter direção anterior
        
        direcao_seta = seta['direcao']
        if direcao_seta == 'frente':
            return 'cima'
        elif direcao_seta == 'esquerda':
            return 'esquerda'
        elif direcao_seta == 'direita':
            return 'direita'
        elif direcao_seta == 'baixo':
            return 'baixo'
        
        return agv_direcao  # Fallback

    def detectar_seta_local(self):
        """
        Simula detecção de seta na posição atual do AGV (sem erro para setas manuais).
        Retorna {'direcao': str, 'confianca': float}
        """
        pos_atual = (self.posicao_robo[0], self.posicao_robo[1])
        if pos_atual in self.setas:
            direcao_real = self.setas[pos_atual]
            confianca = 1.0  # Sempre alta confiança para setas manuais
            print(f"Detectou {direcao_real} em {pos_atual}")
        else:
            direcao_real = 'incerto'
            confianca = 0.0
            print(f"Incerto em {pos_atual}")
        return {'direcao': direcao_real, 'confianca': confianca}

    def executar_loop(self):
        """
        Loop básico para manter a simulação rodando (para testes manuais).
        """
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.mover_frente()
                    elif event.key == pygame.K_LEFT:
                        self.virar_esquerda()
                    elif event.key == pygame.K_RIGHT:
                        self.virar_direita()
            self.atualizar_tela()
            self.clock.tick(30)  # 30 FPS