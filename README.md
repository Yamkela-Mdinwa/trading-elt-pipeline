trading-elt-pipeline/
│
├── data/                       
│   └── simulated_trades.csv        # Source data
│
├── db/                             # (Optional) Database files or notes
│
├── src/
│   ├── extract/
│   │   └── extract_from_csv.py     # Extract stage
│   │
│   ├── load/
│   │   ├── create_tables.sql        # Table creation
│   │   ├── db_utils.py               # Database helpers
│   │   └── load_raw.py               # Loads raw data
│   │
│   ├── transform/
│   │   ├── transform_clean.sql       # SQL transformations for clean table
│   │   └── build_clean_table.py      # Executes transform SQL
│   │
│   └── visualise/
│       └── equity_curve.py           # Creates equity curve plot
│
├── run_pipeline.sh                    # Main ETL pipeline runner
├── .env                               # Environment variables (ignored)
├── .gitignore
└── README.md

