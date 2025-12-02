-- Raw table as it is from source

CREATE TABLE IF NOT EXISTS raw_trades (
    trade_id TEXT PRIMARY KEY,
    trade_time TIMESTAMP,
    instrument TEXT,
    side TEXT,
    quantity NUMERIC,
    price NUMERIC,
    fees NUMERIC,
    account_balance NUMERIC
);

-- Cleaned/transformed table

CREATE TABLE IF NOT EXISTS clean_trades (
    trade_id TEXT PRIMARY KEY,
    trade_time TIMESTAMP,
    instrument TEXT,
    side TEXT,
    quantity NUMERIC,
    price NUMERIC,
    fees NUMERIC,
    account_balance NUMERIC,
    pnl NUMERIC,
    trade_day DATE,
    side_normalised TEXT,
    trade_type TEXT
);

