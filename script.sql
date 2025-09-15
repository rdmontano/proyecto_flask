-- Crear base de datos
CREATE DATABASE IF NOT EXISTS desarrollo_web;
USE desarrollo_web;

-- Crear tabla usuarios
CREATE TABLE IF NOT EXISTS usuarios (
    id_usuario INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    mail VARCHAR(100) UNIQUE NOT NULL
);
