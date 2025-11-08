from spyne import Application, rpc, ServiceBase, Double
from spyne.protocol.soap import Soap11
from spyne.server.wsgi import WsgiApplication
from wsgiref.simple_server import make_server

# --- Definición del Servicio de Temperatura ---
class TempConverterService(ServiceBase):
    @rpc(Double, _returns=Double)
    def celsius_to_fahrenheit(ctx, celsius):
        return (celsius * 9 / 5) + 32

    @rpc(Double, _returns=Double)
    def fahrenheit_to_celsius(ctx, fahrenheit):
        return (fahrenheit - 32) * 5 / 9

    @rpc(Double, _returns=Double)
    def fahrenheit_to_kelvin(ctx, fahrenheit):
        celsius = (fahrenheit - 32) * 5 / 9
        return celsius + 273.15

# --- Configuración del Servidor ---
application = Application([TempConverterService],
    tns='com.example.soap.temp',
    in_protocol=Soap11(validator='soft'),
    out_protocol=Soap11()
)

wsgi_app = WsgiApplication(application)

if __name__ == '__main__':
    # Publicamos este servicio en el puerto 8080
    server_port = 8080
    server = make_server('localhost', server_port, wsgi_app)
    print(f"Servicio de Temperatura publicado en: http://localhost:{server_port}/?wsdl")
    server.serve_forever()