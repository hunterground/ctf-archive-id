CREATE DATABASE IF NOT EXISTS capresObit;
USE capresObit;

CREATE TABLE IF NOT EXISTS capresObit (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nama VARCHAR(255) NOT NULL UNIQUE,
    visi VARCHAR(255) NOT NULL
);

INSERT INTO capresObit (nama, visi) VALUES
('Bang Fedra', 'Program ke niffong gratis'),
('Dek Riyoh', 'Program usdt gratis'),
('Dek Bobih', 'Program warteg gratis'),
('Dek Opan', 'Program-er'),
('Dek Suhadi', 'Program running successfully');
