from codigo_hija_autos import auto_BMW_serie_5
from codigo_hija2_autos import auto_Audi_A6

auto1 = auto_BMW_serie_5("BMW serie 5", "blanco", "i5 M60", "4", "4p", "gasolina", "BMW")
auto2 = auto_Audi_A6("Audi A6", "negro", "2.0 TFSI (170 CV)", "4", "4p", "gasolina", "41.580 euros")

print("auto 1 ")
auto1.mostrar_info()
auto1.arranque()
auto1.apagado()
auto1.aceleracion_y_frenado()
auto1.sistema_de_direccion()
auto1.climatizacion()
auto1.tipo_de_seguridad()
auto1.luces()
auto1.sistema_de_ventanas()
auto1.la_empresa_del_modelo()

print("\nauto 2 ")
auto2.mostrar_info()
auto2.arranque()
auto2.apagado()
auto2.aceleracion_y_frenado()
auto2.sistema_de_direccion()
auto2.climatizacion()
auto2.tipo_de_seguridad()
auto2.reutilizacion()
auto2.valor_del_coche()
