create database productosdb;
use productosdb;

create table productos(
id int auto_increment primary key not null,
nombre varchar(100),
precio decimal(10,2),
cantidad int,
categoria varchar(50),
codigo varchar(50),
estado varchar(20),
fecha date
);

insert into productos values(null,'Celular Samsung A54',1500000,10,'Electrónica','COD001','Disponible','2025-08-24');

select * from productos;

UPDATE productos SET productos.nombre = 'iPhone 15',productos.precio = 5500000,productos.cantidad = 5,productos.categoria = 'Electrónica',productos.codigo = 'COD002',productos.estado = 'Agotado',productos.fecha = '2025-08-25'WHERE productos.id = 2;

DELETE from productos WHERE productos.id = 2;