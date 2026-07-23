CREATE TABLE IF NOT EXISTS weather_daily (
    date DATE PRIMARY KEY,
    city VARCHAR(50),
    temperature_max DOUBLE PRECISION,
    temperature_min DOUBLE PRECISION,
    precipitation DOUBLE PRECISION,
    wind_speed_max DOUBLE PRECISION
);