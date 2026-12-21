-- create raw table
CREATE TABLE IF NOT EXIST {bronze_raw_table} (
    id UNIQUE PRIMARY KEY,
    Tanggal DATETIME,
    Jam TEXT,
    DateTime DATETIME,
    Coordinates TEXT,
    Lintang TEXT,
    Bujur TEXT,
    Magnitude FLOAT,
    Kedalaman TEXT,
    Wilayah TEXT,
    Dirasakan TEXT,
    fetch_timestamp DATETIME,
)

-- upsert from staging to raw table
MERGE INTO {bronze_raw_table} as target
USING {bronze_staging_table} as source

ON target.id = source.id

WHEN NOT MATCHED THEN
    INSERT *