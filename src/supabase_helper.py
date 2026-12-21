import os
from supabase import create_client, Client

def get_client(url,key) :
    try :
        supabase_client : Client = create_client(url, key)
        return supabase_client
    except Exception as e :
        print(e)

def upsert(supabase_client,schema_name:str, table_name: str, data: dict) :
    try :
        response = (
        supabase_client\
        .schema(schema_name)
        .table(table_name)
        .upsert(data,on_conflict="id")
        .execute())
        
        print(f"Upsert successfully with row inserted : {len(response.data)}")
    except Exception as e :
        print(e)