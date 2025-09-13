CREATE DATABASE IF NOT EXISTS constancias; 
USE constancias;

DROP TABLE IF EXISTS certificados; 
DROP TABLE IF EXISTS participaciones; 
DROP TABLE IF EXISTS evento; 
DROP TABLE IF EXISTS personal; 

CREATE TABLE personal(
    id_persona INT PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(100) NOT NULL
);

CREATE TABLE evento(
    id_evento INT PRIMARY KEY AUTO_INCREMENT, 
    nombre_evento VARCHAR(150) NOT NULL,
    fecha_evento DATE NOT NULL,
    organizador VARCHAR(100) NOT NULL 
);

CREATE TABLE participaciones(
    id_participacion INT PRIMARY KEY AUTO_INCREMENT,
    id_persona INT NOT NULL,
    id_evento INT NOT NULL,
    rol VARCHAR(50) NOT NULL,
    FOREIGN KEY (id_persona) REFERENCES personal(id_persona),
    FOREIGN KEY (id_evento) REFERENCES evento(id_evento)
);

CREATE TABLE certificados(
    id_certificado INT PRIMARY KEY AUTO_INCREMENT,
    id_participacion INT NOT NULL,
    fecha_emision DATE DEFAULT (CURRENT_DATE),
    formato TEXT NOT NULL,
    plantilla varchar(50),
    FOREIGN KEY (id_participacion) REFERENCES participaciones(id_participacion)
);

