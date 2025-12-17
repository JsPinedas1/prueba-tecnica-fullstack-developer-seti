SELECT DISTINCT cli.nombre AS NombreCliente
FROM cliente cli
JOIN inscripcion ins ON cli.id = ins.idCliente
JOIN producto prod ON ins.idProducto = prod.id
WHERE NOT EXISTS (
  SELECT 1
  FROM disponibilidad disp
  WHERE disp.idProducto = prod.id
    AND disp.idSucursal NOT IN (
      SELECT vis.idSucursal
      FROM visita vis
      WHERE vis.idCliente = cli.id
    )
);
