CREATE TABLE IF NOT EXISTS `registro` (
  `id` INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
  `nombre` varchar(30) NOT NULL,
  `descripcion` varchar(120) NOT NULL,
  `cantidad` int NOT NULL,
  `precio` REAL NOT NULL,
  `categoria` varchar(30) DEFAULT NULL,
  `date_created` DATE NULL,
  `date_updated` DATE NULL
);