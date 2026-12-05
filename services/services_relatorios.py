from db.get_connection import conectar as connection

def serviceRelatorioVendasDiario(data_escolhida):
    dataConsulta = data_escolhida
    con = connection()
    try:
        with con:
            try:
                listaDados = []
                cur = con.cursor()
                script = "SELECT id, discount, totalValue FROM selling WHERE sellingDate = ? "
                
                cur.execute(script, (dataConsulta,) )
                dados = cur.fetchall()
                for dado in dados :
                    # Dicionario venda
                    # ----------------
                    venda = {"idSelling": dado[0],
                             "discount":dado[1],
                             "totalValue":dado[2],
                             "detalhe":[]}

                    # Dicionario venda > Incluir os detalhes
                    # --------------------------------------
                    idSelling = dado[0] 
                    script = "SELECT id, productId, productCode, productName, productPrice, productQuantity FROM sellingDetails WHERE sellingId = ?"
                    cur.execute(script, (idSelling,) )
                    produtos = cur.fetchall()
                    for produto in produtos :
                        venda["detalhe"].append({
                            "productId": produto[1],
                            "productCode" : produto[2],
                            "productName" : produto[3],
                            "productPrize": produto[4],
                            "productQuantity": produto[5]
                        })
                    # Incluindo dicionario para lista (cada venda)
                    listaDados.append(venda)
            finally:
                cur.close()
            return listaDados
    finally:
        con.close()

def serviceRelatorioVendasMensal(dados):

    # Lista de "dados" : 
    # indice "0": mes 
    # indice "1": ano

    dados = dados
    mesInicial = dados[0]
    anoInicial = dados[1]

    
    # Checagem de data quando for '12'
    dataInicial = anoInicial + "-" + mesInicial + "-" + "01"

    if int(mesInicial) > 11 : 
        string_mesFinal = "01"
        anoFinal = str(int(anoInicial) + 1)
    else:
        mesFinal = int(mesInicial) + 1
        string_mesFinal = str(mesFinal).zfill(2)
        anoFinal = anoInicial
    
    dataFinal = f"{anoFinal}-{string_mesFinal}-01"
    
    con = connection()

    try:
        with con :
            try:
                cur = con.cursor()
                # Procedimento para consulta por mes
                listaDados = []
                script = "SELECT id, discount, totalValue, sellingDate FROM selling WHERE sellingDate >= ? AND sellingDate < ? ORDER BY sellingDate ASC"
                # 0: id
                # 1: discount
                # 2: totalValue
                # 3: sellingDate
                cur.execute(script, (dataInicial,dataFinal, ) )
                dados = cur.fetchall()
                for dado in dados :
                    # Dicionario venda
                    # ----------------
                    venda = {"idSelling": dado[0],
                             "discount":dado[1],
                             "totalValue":dado[2],
                             "sellingDate":dado[3],
                             "detalhe":[]}

                    # Dicionario venda > Incluir os detalhes
                    # --------------------------------------
                    idSelling = dado[0] 
                    script = "SELECT id, productId, productCode, productName, productPrice, productQuantity FROM sellingDetails WHERE sellingId = ?"
                    # 0: id
                    # 1: productId
                    # 2: productCode
                    # 3: productName
                    # 4: productPrice
                    # 5: productQuantity

                    cur.execute(script, (idSelling,) )
                    produtos = cur.fetchall()
                    for produto in produtos :
                        venda["detalhe"].append({
                            "productId": produto[1],
                            "productCode" : produto[2],
                            "productName" : produto[3],
                            "productPrize": produto[4],
                            "productQuantity": produto[5]
                        })
                    # Incluindo dicionario para lista (cada venda)
                    listaDados.append(venda)
            finally:
                cur.close()
            return listaDados
    finally:
        con.close()    
    pass
