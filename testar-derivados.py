import requests
import time
import json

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
    "PHPSESSID": "01b4a27igl0b02krdtqc78hjtu"
}


FRASE_ENTREGUE = "OBJETO ENTREGUE AO DESTINAT"


with open("derivados.txt", "r", encoding="utf-8") as f:
    codigos = [linha.strip() for linha in f if linha.strip()]

print(f"{len(codigos)} códigos carregados do arquivo.")
print("Iniciando testes...\n")

for codigo in codigos:
    print(f"Testando código: {codigo}")

    data = {
        "origem": "form_rastreio_encomendas_sem_dados_destinatario",
        "txtObjetos": codigo,
        "txtR1RastreioEncomendas": ""
    }

    try:
        response = requests.post(url, headers=headers, cookies=cookies, data=data, timeout=10)
        resposta_texto = response.text

        print("Status:", response.status_code)
        print("Resposta:", resposta_texto)

        
        if FRASE_ENTREGUE not in resposta_texto.upper():
            with open("encontrados-derivados.txt", "a", encoding="utf-8") as f:
                f.write(f"{codigo} -> {resposta_texto}\n")
            print("⚠️ Salvo em encontrados.txt (não contém entrega)")
        else:
            print("✔ Este código está ENTREGUE — não salvar.")

    except Exception as e:
        print("Erro ao enviar request:", e)

    time.sleep(0.5)

print("\nFinalizado! Todos os códigos foram testados.")
