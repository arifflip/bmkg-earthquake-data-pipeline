from google.cloud import bigquery

def write_to_bigquery(client,data,target_table) :

    #setup job config
    job_config = bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")

    # define data, tabel target
    job = client.load_table_from_dataframe(
        data,
        target_table,
        job_config=job_config
    )

    #run the job
    job.result()
    
    print("Upload completed!")
    print(f"Rows uploaded: {job.output_rows}")

def delete_table(client,target_table) :

    client.delete_table(target_table,not_found_ok=True)
    print(f"{target_table} has deleted")
