PAISES = {
  "EC": "Ecuador",
  "CO": "Colombia",
  "PE": "Perú",
  "BR": "Brasil",
  "AR": "Argentina",
  "MX": "México",
  "CL": "Chile",
  "VE": "Venezuela",
  "BO": "Bolivia",
}

def buscar_pais(identificador):
  cod_pais = identificador[:2].upper()
  
  pais = PAISES.get(cod_pais, "País desconocido.")
  return pais