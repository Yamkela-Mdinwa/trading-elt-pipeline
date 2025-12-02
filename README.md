trading-elt-pipeline/
│
├── data/                       # Source CSV files
│   └── simulated_trades.csv
│
├── db/                         # Local PostgreSQL database files (if used)
│
├── src/
│   ├── extract/
│   │   └── extract_from_csv.py
│   │
│   ├── load/
│   │   ├── create_tables.sql      # Creates raw & clean tables if missing
│   │   ├── db_utils.py            # Database connection & helpers
│   │   └── load_raw.py            # Loads extracted data into raw_trades
│   │
│   ├── transform/
│   │   ├── transform_clean.sql    # SQL transformations for clean_trades
│   │   └── build_clean_table.py   # Applies SQL transform
│   │
│   └── visualize/
│       └── equity_curve.py        # Builds PnL / equity curve chart
│
├── run_pipeline.sh                # Runs the full ETL pipeline
├── test.py
├── .env                           # (ignored) DB connection settings
└── .gitignore
