-- nome: faturamento_por_cliente
SELECT c.cliente, COUNT(*) AS pedidos, SUM(p.valor) AS total
FROM pedidos p
JOIN clientes c ON c.cliente_id = p.cliente_id
WHERE p.status = 'Entregue'
GROUP BY c.cliente_id
ORDER BY total DESC;

-- nome: faturamento_por_mes
SELECT substr(data_entrega, 1, 7) AS mes, SUM(valor) AS total
FROM pedidos
WHERE status = 'Entregue'
GROUP BY mes
ORDER BY mes;

-- nome: pedidos_atrasados
SELECT p.pedido, c.cliente, p.descricao, p.status, p.valor,
       CAST(julianday(:posicao) - julianday(p.data_entrega) AS INTEGER) AS dias_atraso
FROM pedidos p
JOIN clientes c ON c.cliente_id = p.cliente_id
WHERE p.status <> 'Entregue' AND p.data_entrega < :posicao
ORDER BY dias_atraso DESC;

-- nome: situacao_da_carteira
SELECT status, COUNT(*) AS pedidos, SUM(valor) AS total
FROM pedidos
GROUP BY status
ORDER BY total DESC;
