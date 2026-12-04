
'''
This is a simple example of using multiple threads in Python.

    https://docs.langchain.com/oss/python/langchain/overview
    
    https://docs.langchain.com/oss/python/langchain/agents

'''


import threading
import requests
from bs4 import BeautifulSoup

urls = [
    'https://docs.langchain.com/oss/python/langchain/agents',
    'https://docs.langchain.com/oss/python/langchain/overview'
]


def fetch_contens(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')
    print(f"Length of content from {url}: {len(soup.get_text())}")


threads = []

for url in urls:
    thread = threading.Thread(target=fetch_contens, args=(url,))
    threads.append(thread)
    thread.start();
    
for thread in threads:
    thread.join()
    
    
print("all threads have completed their execution.")