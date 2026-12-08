import os, requests

BASE='https://openlibrary.org/search.json'
def search_books(query):
 timeout=float(os.getenv('OPEN_LIBRARY_TIMEOUT','8'))
 response=requests.get(BASE,params={'q':query,'limit':10,'fields':'key,title,author_name,first_publish_year,number_of_pages_median,cover_i'},timeout=timeout,headers={'User-Agent':'EstanteAcademicProject/1.0'})
 response.raise_for_status(); payload=response.json()
 if not isinstance(payload,dict) or not isinstance(payload.get('docs',[]),list): raise ValueError('Resposta inesperada da Open Library')
 results=[]
 for row in payload.get('docs',[]):
  key=row.get('key',''); cover=row.get('cover_i')
  results.append({'titulo':row.get('title',''),'autor':', '.join(row.get('author_name',[])[:3]),'ano_publicacao':row.get('first_publish_year'),'num_paginas':row.get('number_of_pages_median'),'open_library_id':key,'capa_url':f'https://covers.openlibrary.org/b/id/{cover}-M.jpg' if cover else ''})
 return results
