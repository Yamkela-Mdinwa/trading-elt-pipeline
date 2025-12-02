INSERT INTO clean_trades (
    trade_id, trade_time, instrument, side, quantity, price,
    fees, account_balance, pnl, trade_day, side_normalised, trade_type
)
SELECT
    trade_id,
    trade_time,
    instrument,
    side,
    quantity,
    price,
    fees,
    account_balance,

    -- SIMPLE PNL ASSUMPTION
    CASE
        WHEN side = 'buy' THEN (1.002 * price - price) * quantity
        WHEN side = 'sell' THEN (price - 0.998 * price) * quantity
        ELSE 0
    END AS pnl,

    trade_time::date AS trade_day,

    UPPER(side) AS side_normalised,

    CASE
        WHEN quantity >= 2 THEN 'swing'
        WHEN quantity BETWEEN 1 AND 1.99 THEN 'intraday'
        ELSE 'scalp'
    END AS trade_type

FROM raw_trades
ON CONFLICT (trade_id) DO NOTHING;

