String c = 'Ateliê Girassol|Sorocaba;Pet Shop Focinho|Votorantim;Escola Pequeno Passo|Sorocaba;Maquetes Horizonte|Itu;Doceria Canela|Votorantim;Bike Center Trilha|Salto;Papelaria Ponto Final|Sorocaba;Estúdio Nuvem|Itu';
String p = '1|Troféu|375|2026-08-11|3;4|Topo de bolo|140|2026-08-22|3;4|Kit de lembrancinhas|670|2026-08-24|3;4|Peça de reposição|70|2026-08-15|3;1|Troféu|90|2026-08-24|3;6|Kit de lembrancinhas|380|2026-08-30|3;1|Maquete|805|2026-08-27|3;6|Troféu|195|2026-09-04|3;1|Maquete|935|2026-08-31|3;1|Maquete|1255|2026-08-29|3;3|Kit de lembrancinhas|235|2026-09-07|3;3|Kit de lembrancinhas|250|2026-09-16|3;3|Kit de lembrancinhas|515|2026-09-12|3;2|Topo de bolo|125|2026-09-17|3;4|Chaveiro personalizado|190|2026-09-19|3;6|Chaveiro personalizado|285|2026-09-24|3;7|Troféu|285|2026-09-26|3;3|Suporte de parede|130|2026-09-25|3;7|Troféu|310|2026-09-30|3;4|Kit de lembrancinhas|525|2026-10-04|3;2|Topo de bolo|95|2026-10-05|3;4|Kit de lembrancinhas|435|2026-10-09|3;3|Maquete|690|2026-10-13|3;1|Suporte de parede|250|2026-10-12|3;8|Kit de lembrancinhas|305|2026-10-10|3;2|Kit de lembrancinhas|505|2026-10-14|3;6|Kit de lembrancinhas|455|2026-10-22|3;4|Chaveiro personalizado|210|2026-10-25|3;2|Troféu|310|2026-10-21|3;5|Maquete|580|2026-10-24|3;8|Kit de lembrancinhas|595|2026-10-20|3;2|Kit de lembrancinhas|240|2026-10-27|3;1|Topo de bolo|120|2026-10-26|3;8|Troféu|230|2026-10-26|3;4|Troféu|340|2026-11-07|3;1|Troféu|100|2026-11-09|3;5|Maquete|1315|2026-11-13|3;5|Suporte de parede|160|2026-11-05|3;5|Kit de lembrancinhas|640|2026-11-19|3;8|Peça de reposição|85|2026-11-17|3;8|Maquete|880|2026-11-13|3;5|Suporte de parede|245|2026-11-27|3;2|Topo de bolo|70|2026-11-23|3;4|Peça de reposição|45|2026-11-26|3;8|Topo de bolo|55|2026-11-23|3;7|Miniatura|95|2026-12-07|3;1|Kit de lembrancinhas|615|2026-12-02|3;2|Miniatura|395|2026-11-30|3;8|Suporte de parede|245|2026-12-04|3;4|Topo de bolo|100|2026-12-13|3;4|Peça de reposição|65|2026-12-17|3;1|Suporte de parede|230|2026-12-09|3;8|Chaveiro personalizado|395|2026-12-19|1;4|Chaveiro personalizado|325|2026-12-16|1;6|Suporte de parede|115|2026-12-18|3;2|Topo de bolo|60|2027-01-01|1;2|Miniatura|245|2026-12-23|3;4|Topo de bolo|120|2026-12-28|1;2|Kit de lembrancinhas|255|2027-01-02|2;6|Peça de reposição|45|2027-01-01|0';
List<String> s = 'Orçamento,Em produção,Pronto,Entregue'.split(',');
Map<String, Account> contas = new Map<String, Account>();
for (Account a : [SELECT Id, Name FROM Account]) contas.put(a.Name, a);
List<String> nomes = new List<String>();
List<Account> novas = new List<Account>();
for (String l : c.split(';')) {
    List<String> v = l.split('\\|');
    nomes.add(v[0]);
    if (!contas.containsKey(v[0])) {
        Account a = new Account(Name = v[0], BillingCity = v[1]);
        novas.add(a);
        contas.put(v[0], a);
    }
}
insert novas;
Set<String> existentes = new Set<String>();
for (Pedido_3D__c x : [SELECT Cliente__c, Valor__c, Data_de_entrega__c FROM Pedido_3D__c]) {
    existentes.add(x.Cliente__c + '|' + Integer.valueOf(x.Valor__c == null ? 0 : x.Valor__c) + '|' + String.valueOf(x.Data_de_entrega__c));
}
List<Pedido_3D__c> pedidos = new List<Pedido_3D__c>();
for (String l : p.split(';')) {
    List<String> v = l.split('\\|');
    Id cliente = contas.get(nomes[Integer.valueOf(v[0]) - 1]).Id;
    if (existentes.contains(cliente + '|' + v[2] + '|' + v[3])) continue;
    pedidos.add(new Pedido_3D__c(Cliente__c = cliente, Descricao__c = v[1], Valor__c = Decimal.valueOf(v[2]), Data_de_entrega__c = Date.valueOf(v[3]), Status__c = s[Integer.valueOf(v[4])]));
}
insert pedidos;
System.debug('Contas novas: ' + novas.size() + ', pedidos novos: ' + pedidos.size() + ', total: ' + [SELECT COUNT() FROM Pedido_3D__c]);
