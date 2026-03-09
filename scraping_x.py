import pandas as pd
import time
import warnings
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

warnings.filterwarnings("ignore", category=UserWarning, module='urllib3')

def executar_scraping(usuario_alvo):
    chrome_options = Options()
    
    chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    lista_posts = []

    try:
        print(f"Acessando o perfil: https://x.com/{usuario_alvo}...")
        driver.get(f"https://x.com/{usuario_alvo}")
        
       
        print("Aguardando carregamento da página (não feche a janela)...")
        time.sleep(15)

        
        driver.execute_script("window.scrollTo(0, 500);")
        time.sleep(3)

        
        tweets = driver.find_elements(By.TAG_NAME, "article")
        print(f"Encontrados {len(tweets)} blocos de conteúdo. Iniciando extração...")

        for tweet in tweets[:5]:
            try:
                
                texto_elemento = tweet.find_element(By.XPATH, ".//div[@data-testid='tweetText']")
                texto = texto_elemento.text
                
                
                data_elemento = tweet.find_element(By.TAG_NAME, "time")
                data_iso = data_elemento.get_attribute("datetime")
                
                lista_posts.append({
                    "autor": usuario_alvo,
                    "descricao": texto.replace('\n', ' '),
                    "data": data_iso
                })
            except Exception:
                continue 

    except Exception as e:
        print(f"Erro durante a execução: {e}")
    
    finally:
        
        try:
            driver.quit()
        except:
            pass

    # salvar resultado
    if lista_posts:
        df = pd.DataFrame(lista_posts)
        df.to_csv("dados_x.csv", index=False, encoding='utf-8-sig')
        print(f"\nSUCESSO! {len(lista_posts)} posts salvos em 'dados_x.csv'.")
    else:
        print("\nAVISO: Nenhum post coletado. O X pode estar exigindo login para ver este perfil.")

if __name__ == "__main__":
    executar_scraping("lulaoficial")