import os
import requests
import pandas as pd
import hashlib

def check_connection(url) :
  response=requests.get(url)
  if response.status_code == 200 :
    return True
  return False

def parse_response(data : dict) :

    list_value=[]

    items=data.get('Infogempa').get('gempa')    
    for item in items :
        list_value.append(item)

    df=pd.DataFrame(list_value)
    
    return df 

def hash_value(value) :

    if isinstance(value,str) :
        return hashlib.md5(value.encode()).hexdigest()

    else :
        return None