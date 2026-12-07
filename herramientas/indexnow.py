#!/usr/bin/env python3
"""Avisa a Bing, Yandex y otros buscadores (IndexNow) de todas las URLs del sitemap.

Se corre solo desde GitHub Actions después de cada publicación.
La clave es pública por diseño: el archivo sitio/<clave>.txt demuestra que el sitio es nuestro.
"""
import json
import os
import re
import urllib.request

KEY = 'f27136d2195ee8c072fcc696af8423fc'
HOST = 'sebastianrincon.co'
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

xml = open(os.path.join(BASE, 'sitio', 'sitemap.xml'), encoding='utf-8').read()
urls = re.findall(r'<loc>([^<]+)</loc>', xml)
body = json.dumps({'host': HOST, 'key': KEY, 'keyLocation': f'https://{HOST}/{KEY}.txt', 'urlList': urls}).encode()
req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body,
                             headers={'Content-Type': 'application/json; charset=utf-8'})
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print('IndexNow:', r.status, len(urls), 'URLs')
except Exception as e:  # nunca romper el deploy por esto
    print('IndexNow falló:', e)
