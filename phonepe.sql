USE phonepe_pulse;
CREATE TABLE aggregated_user (
    id INT PRIMARY KEY AUTO_INCREMENT,
    state VARCHAR(50),
    year INT,
    quarter INT,
    registered_users BIGINT,
    app_opens BIGINT,
    response_timestamp BIGINT
);
CREATE TABLE aggregated_transaction (
    id INT PRIMARY KEY AUTO_INCREMENT,
    state VARCHAR(50),
    year INT,
    quarter INT,
    transaction_type VARCHAR(100),
    count BIGINT,
    amount DECIMAL(30,2),
    response_timestamp BIGINT
);
CREATE TABLE aggregated_insurance (
    id INT PRIMARY KEY AUTO_INCREMENT,
    state VARCHAR(50),
    year INT,
    quarter INT,
    insurance_type VARCHAR(100),
    count BIGINT,
    amount DECIMAL(15,2),
    response_timestamp BIGINT
);
SELECT* FROM aggregated_user;
SELECT year, quarter, SUM(registered_users)
FROM aggregated_user
GROUP BY year, quarter;
ALTER TABLE aggregated_insurance
MODIFY amount DECIMAL(30,2);
CREATE TABLE map_user (
    id INT PRIMARY KEY AUTO_INCREMENT,
    state VARCHAR(50),
    district VARCHAR(100),
    year INT,
    quarter INT,
    registered_users BIGINT,
    app_opens BIGINT,
    response_timestamp BIGINT
);

CREATE TABLE map_transaction (
    id INT PRIMARY KEY AUTO_INCREMENT,
    state VARCHAR(50),
    district VARCHAR(100),
    year INT,
    quarter INT,
    count BIGINT,
    amount DECIMAL(30,2),
    response_timestamp BIGINT
);

CREATE TABLE map_insurance (
    id INT PRIMARY KEY AUTO_INCREMENT,
    state VARCHAR(50),
    district VARCHAR(100),
    year INT,
    quarter INT,
    count BIGINT,
    amount DECIMAL(30,2),
    response_timestamp BIGINT
);

CREATE TABLE top_user (
    id INT PRIMARY KEY AUTO_INCREMENT,
    state VARCHAR(50),
    district VARCHAR(100),
    year INT,
    quarter INT,
    registered_users BIGINT,
    response_timestamp BIGINT
);

CREATE TABLE top_transaction (
    id INT PRIMARY KEY AUTO_INCREMENT,
    state VARCHAR(50),
    district VARCHAR(100),
    year INT,
    quarter INT,
    transaction_type VARCHAR(100),
    count BIGINT,
    amount DECIMAL(30,2),
    response_timestamp BIGINT
);

CREATE TABLE top_insurance (
    id INT PRIMARY KEY AUTO_INCREMENT,
    state VARCHAR(50),
    district VARCHAR(100),
    year INT,
    quarter INT,
    insurance_type VARCHAR(100),
    count BIGINT,
    amount DECIMAL(30,2),
    response_timestamp BIGINT
);
drop tables map_user;
select* from aggregated_insurance;
ALTER TABLE map_user
CHANGE COLUMN state country VARCHAR(50),
CHANGE COLUMN district state VARCHAR(100);
ALTER TABLE map_transaction
CHANGE COLUMN state country VARCHAR(50),
CHANGE COLUMN district state VARCHAR(100);
ALTER TABLE map_insurance
CHANGE COLUMN state country VARCHAR(50),
CHANGE COLUMN district state VARCHAR(100);
DESCRIBE map_user;
SELECT SUM(country IS NULL) AS null_count
FROM map_user;
CREATE TABLE device_usage (
    id INT AUTO_INCREMENT PRIMARY KEY,
    year INT,
    quarter INT,
    brand VARCHAR(100),
    count BIGINT,
    percentage FLOAT
);
DELETE FROM aggregated_insurance WHERE id<20;
ALTER TABLE aggregated_transaction ADD COLUMN name VARCHAR(100);
ALTER TABLE aggregated_insurance ADD COLUMN name VARCHAR(100);






