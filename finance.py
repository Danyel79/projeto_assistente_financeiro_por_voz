def calcular_aporte_mensal(meta, taxa, meses):
    i = taxa / 100
    
    if i == 0:
        return meta / meses
    
    pmt = meta / (((1 + i) ** meses - 1) / i)
    return round(pmt, 2)