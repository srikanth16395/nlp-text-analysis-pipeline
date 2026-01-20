import os
import requests
import pandas as pd
from bs4 import BeautifulSoup

def scrape_articles(input_excel, output_dir):
    df = pd.read_excel(input_excel)
    os.makedirs(output_dir, exist_ok=True)

    for _, row in df.iterrows():
        url_id = str(row["URL_ID"])
        url = row["URL"]

        try:
            response = requests.get(url, timeout=10)
            soup = BeautifulSoup(response.text, "html.parser")

            title = soup.title.text if soup.title else ""
            paragraphs = soup.find_all("p")
            content = "\n".join(p.get_text() for p in paragraphs)

            with open(f"{output_dir}/{url_id}.txt", "w", encoding="utf-8") as f:
                f.write(f"{title}\n\n{content}")

        except Exception as e:
            print(f"Failed for {url_id}: {e}")