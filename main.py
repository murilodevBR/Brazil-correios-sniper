import requests
import random
import time
import json

def gerar_codigo_numerico():
    
    base = [random.randint(0, 9) for _ in range(8)]
    
    
    pesos = [8, 6, 4, 2, 3, 5, 9, 7]
    
   
    soma = sum(d * p for d, p in zip(base, pesos))
    
    
    resto = soma % 11
    dv = 11 - resto
    
   
    if dv == 10:
        dv = 0
    elif dv == 11:
        dv = 5

    
    codigo = ''.join(str(d) for d in base) + str(dv)
    return f"AB{codigo}BR"
    

def gerar_codigo():
    numero = random.randint(100000000, 999999999)
    return f"AN{numero}BR"

url = "https://conecta.log.br/view/jsRastreio.php"

headers = {
    "Sec-Ch-Ua-Platform": "\"Windows\"",
    "Sec-Ch-Ua": "\"Chromium\";v=\"142\", \"Microsoft Edge\";v=\"142\", \"Not_A Brand\";v=\"99\"",
    "Sec-Ch-Ua-Mobile": "?0",
    "X-Requested-With": "XMLHttpRequest",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0",
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Dnt": "1",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": "https://conecta.log.br",
    "Sec-Fetch-Site": "same-origin",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Dest": "empty",
    "Referer": "https://conecta.log.br/rastreio.php",
    "Accept-Encoding": "gzip, deflate, br",
    "Accept-Language": "pt-BR,pt;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
    "Priority": "u=1, i",
    "Connection": "keep-alive"
}

cookies = {
    "PHPSESSID": "0buuds1r2slt1t5dvtg0q2dg36"
}

RESPOSTA_PADRAO = {
    "sucesso": False,
    "mensagem": "Nenhum objeto encontrado na base de dados."
}

print("Iniciando loop... (Ctrl+C para parar)")

while True:
    codigo = gerar_codigo_numerico()
    print(f"\nEnviando código: {codigo}")

    data = {
        "origem": "form_rastreio_encomendas_sem_dados_destinatario",
        "txtObjetos": codigo,
        "txtR1RastreioEncomendas": ""
    }

    try:
        response = requests.post(url, headers=headers, cookies=cookies, data=data, timeout=10)
        print("Status:", response.status_code)
        print("Resposta:", response.text)

      
        try:
            json_resposta = response.json()
        except:
            json_resposta = None

        
        if json_resposta != RESPOSTA_PADRAO:
            with open("encontrados.txt", "a", encoding="utf-8") as f:
                f.write(f"{codigo} -> {response.text}\n")
            print("⚠️ CÓDIGO DIFERENTE DETECTADO! Salvo em encontrados.txt")

    except Exception as e:
        print("Erro ao enviar request:", e)

    time.sleep(0.5)
