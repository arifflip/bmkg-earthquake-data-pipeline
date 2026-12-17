from google.cloud import bigquery
from google.oauth2 import service_account

def get_client(BIGQUERY_CREDENTIAL) :

    #setup credential
    credentials = service_account.Credentials.from_service_account_file(BIGQUERY_CREDENTIAL)

    #initiate client interface to connect with bigquer
    client = bigquery.Client(
        credentials=credentials,
        project=credentials.project_id
    )

    return client