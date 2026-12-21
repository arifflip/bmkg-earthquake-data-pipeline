import os
import requests
import hashlib
import json
from datetime import datetime

def check_connection(url) :
  response=requests.get(url)
  if response.status_code == 200 :
    return True
  return False

def add_surrogate_key(data :dict) -> list :
    
    list_holder=[]
    for gempa_instance in data.get('Infogempa').get('gempa') :

        #add add surogate key using hash hash value combine from 3 variables 
        hashed_id=hash_value(hash_value(gempa_instance['Jam'] + gempa_instance['Coordinates'] + gempa_instance['Magnitude']))
        gempa_instance = {"id": hashed_id, **gempa_instance}
        
        list_holder.append(gempa_instance)

    return list_holder

def add_timestamp(data :dict,timestamp : str, key_name : str) -> list :
    
    list_holder=[]
    for dict in data :

        dict[key_name] = timestamp

        list_holder.append(dict)

    return list_holder


def hash_value(value) :

    if isinstance(value,str) :
        return hashlib.md5(value.encode()).hexdigest()

    else :
        return None

def lower_case_key_name(data : list) -> list :
    list_holder=[]
    
    try :
        for item in data :
            dict_result=[{key.lower():value for key, value in item.items()}]
            list_holder.append(dict_result)

        return list_holder

    except Exception as e :
        print(e)