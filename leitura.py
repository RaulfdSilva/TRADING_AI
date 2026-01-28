import ccxt
import time
import pandas as pd
from datetime import datetime
import pywhatkit as kit

# --- 1. CONFIGURAÇÕES (Fácil de mudar depois) ---
SIMBOLO = 'BTC/USDT'
ARQUIVO_DADOS = 'historico_precos.csv'
TELEFONE_DESTINO = '+5527999999999'

# --- 2. FUNÇÕES (Os módulos reutilizáveis) ---

def buscar_preco():
    """Módulo Conector: Busca o preço na corretora"""
    exchange = ccxt.binance()
    ticker = exchange.fetch_ticker(SIMBOLO)
    return ticker['last']

def salvar_historico(preco):
    """Módulo de Registro: Salva os dados para a IA ler depois"""
    agora = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    df = pd.DataFrame({'Data': [agora], 'Preco': [preco]})
    df.to_csv(ARQUIVO_DADOS, mode='a', index=False, header=not pd.io.common.file_exists(ARQUIVO_DADOS))

def enviar_relatorio(preco):
    """Módulo Mensageiro: Te avisa no WhatsApp"""
    mensagem = f"Bot Cripto: {SIMBOLO} está custando ${preco:,.2f}"
    kit.sendwhatmsg_instantly(TELEFONE_DESTINO, mensagem, wait_time=15, tab_close=True)

# --- 3. O MOTOR (Onde a mágica acontece) ---

print("Iniciando o seu sistema automatizado...")

while True:
    try:
        # Passo A: Pega o preço
        valor_atual = buscar_preco()
        
        # Passo B: Guarda na memória (CSV)
        salvar_historico(valor_atual)
        
        # Passo C: Te avisa (WhatsApp)
        enviar_relatorio(valor_atual)
        
        print(f"Sucesso! Próxima atualização em 1 hora.")
        time.sleep(3600) 
        
    except Exception as e:
        print(f"Ocorreu um erro, tentando novamente em 1 minuto: {e}")
        time.sleep(60)