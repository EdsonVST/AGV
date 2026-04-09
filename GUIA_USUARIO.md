# Guia Detalhado do Usuário - Simulação AGV

Este guia fornece instruções passo a passo para que qualquer pessoa, mesmo sem conhecimento prévio em programação, possa executar e utilizar a simulação de um Veículo Guiado Automatizado (AGV) desenvolvida em Python.

## Pré-requisitos

Antes de começar, certifique-se de que seu computador atenda aos seguintes requisitos:

- **Sistema Operacional**: Windows 10 ou superior (este guia é específico para Windows).
- **Python**: Versão 3.8 ou superior instalada. Se não tiver, siga as instruções na seção "Instalação do Python".
- **Espaço em Disco**: Pelo menos 100 MB de espaço livre.
- **Conexão com a Internet**: Necessária para baixar as dependências.

## Instalação do Python (se necessário)

Se você não tem o Python instalado, siga estes passos:

1. Abra seu navegador web e vá para o site oficial do Python: [python.org](https://www.python.org/downloads/).
2. Clique em "Download Python 3.x.x" (escolha a versão mais recente estável, como 3.11 ou 3.12).
3. Execute o arquivo baixado (geralmente chamado `python-3.x.x-amd64.exe`).
4. Na tela de instalação:
   - Marque a opção "Add Python to PATH" (Adicionar Python ao PATH).
   - Clique em "Install Now" (Instalar Agora).
5. Aguarde a instalação terminar e clique em "Close" (Fechar).
6. Verifique se o Python foi instalado corretamente:
   - Abra o Prompt de Comando (pressione Win + R, digite `cmd` e pressione Enter).
   - Digite `python --version` e pressione Enter.
   - Você deve ver algo como "Python 3.x.x".

## Configuração do Ambiente

O projeto já inclui um ambiente virtual (venv) configurado. Siga estes passos:

1. Abra o Prompt de Comando ou PowerShell.
2. Navegue até a pasta do projeto:
   ```
   cd C:\Users\edsons\Desktop\AGV
   ```
   (Substitua "edsons" pelo seu nome de usuário se for diferente).

3. Ative o ambiente virtual:
   ```
   .venv\Scripts\activate
   ```
   Você deve ver `(.venv)` no início da linha de comando, indicando que o ambiente está ativo.

## Instalação das Dependências

As bibliotecas necessárias estão listadas no arquivo `requirements.txt`. Instale-as com o seguinte comando:

1. Certifique-se de que o ambiente virtual está ativado (veja passo anterior).
2. Execute:
   ```
   pip install -r requirements.txt
   ```
3. Aguarde o download e instalação. Isso pode levar alguns minutos dependendo da sua conexão com a internet.

## Execução do Programa

Agora você está pronto para executar a simulação:

1. Certifique-se de que o ambiente virtual está ativado e você está na pasta do projeto.
2. Execute o programa principal:
   ```
   python main.py
   ```
3. Uma janela do simulador deve abrir, mostrando o mapa, o AGV e informações em tempo real.

## Como Utilizar a Simulação

### O que você verá:
- **Mapa**: Um caminho verde com obstáculos cinzas.
- **AGV**: Um veículo representado no mapa que se move automaticamente.
- **Setas**: Indicadores azuis que aparecem em pontos específicos.
- **Painel de Informações**: Mostra logs de detecção, decisão e ação.

### Como funciona:
1. O AGV detecta setas no caminho (simulado).
2. Baseado na detecção, decide a ação: seguir em frente, virar esquerda, virar direita ou parar.
3. Há uma chance de 20% de erro na detecção, simulando cenários reais.
4. O AGV se move automaticamente a cada segundo.

### Interação:
- Observe a simulação em tempo real.
- Os logs no terminal mostram detalhes técnicos.
- Para parar a simulação, feche a janela do Pygame ou pressione Ctrl+C no terminal.

## Executando os Testes

Para verificar se tudo está funcionando corretamente:

1. Certifique-se de que o ambiente virtual está ativado.
2. Execute os testes:
   ```
   pytest
   ```
3. Todos os testes devem passar (indicado por pontos verdes ou mensagens de sucesso).

## Solução de Problemas

### Problema: "python não é reconhecido como comando"
- Solução: Reinstale o Python marcando "Add Python to PATH" ou adicione manualmente o Python ao PATH do sistema.

### Problema: Erro ao instalar dependências
- Solução: Verifique sua conexão com a internet. Tente novamente. Se persistir, instale as bibliotecas individualmente: `pip install opencv-python pygame numpy pytest`.

### Problema: A janela do simulador não abre
- Solução: Certifique-se de que o ambiente virtual está ativado e você executou `python main.py` na pasta correta. Verifique se há erros no terminal.

### Problema: Erro de importação de módulos
- Solução: Execute `pip install -r requirements.txt` novamente. Certifique-se de que está no ambiente virtual correto.

### Problema: Testes falham
- Solução: Verifique se todas as dependências estão instaladas. Execute `python -c "import cv2; import pygame; import numpy"` para testar as importações.

Se você encontrar outros problemas, verifique os logs no terminal para mensagens de erro específicas.

## Conclusão

Seguindo este guia, você deve ser capaz de executar e observar a simulação do AGV funcionando. A simulação demonstra conceitos de percepção visual, tomada de decisão e navegação autônoma em um ambiente controlado.

Para mais detalhes técnicos, consulte o arquivo `README.md` no projeto.