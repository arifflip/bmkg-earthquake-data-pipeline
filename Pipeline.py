from dotenv import load_dotenv
load_dotenv()
import os

from src.extract import *
from src.supabase_helper import get_client, upsert

#get bmkg api url, supabase url and its api key
api_url=os.getenv("API_URL")
supabase_url=os.getenv("supabase_url")
supabase_key=os.getenv("supabase_key")
bronze_table_name=os.getenv("bronze_raw_table")

#get client object
supabase_client=get_client(supabase_url,supabase_key)

try :

    #get data from api
    response=requests.get(api_url)

    #createe unique id using surrogate key from hash fucntion
    list_gempa=add_surrogate_key(data=response.json())

    #add timestamp to mark fetch time
    current_time=datetime.now().strftime('%m-%d-%Y %H:%M')
    list_gempa=add_timestamp(data=list_gempa,timestamp=current_time,key_name='fetch_timestamp')

    #lowercase key name
    list_gempa=lower_case_key_name(list_gempa)

    #upsert to supabase
    upsert(supabase_client,schema_name='bronze',table_name=bronze_table_name,data=list_gempa)

except Exception as e:
    print("e")