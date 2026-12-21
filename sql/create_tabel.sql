-- Create raw table
CREATE TABLE IF NOT EXISTS bronze.`{bronze_raw_table}` (
    id TEXT NOT NULL,
    Tanggal TEXT,
    Jam TEXT,
    DateTime TIMESTAMP,
    Coordinates TEXT,
    Lintang TEXT,
    Bujur TEXT,
    Magnitude DOUBLE PRECISION,
    Kedalaman TEXT,
    Wilayah TEXT,
    Dirasakan TEXT,
    fetch_timestamp TIMESTAMP,

    PRIMARY KEY (id)
);
