from wsgiref.simple_server import make_server
from datetime import datetime
import uuid

from spyne import Application, rpc, ServiceBase, Unicode, Boolean, ComplexModel
from spyne.protocol.soap import Soap11
from spyne.server.wsgi import WsgiApplication


class LoginResponse(ComplexModel):
    success = Boolean
    message = Unicode
    token = Unicode(nullable=True)


class LoginService(ServiceBase):
    @rpc(Unicode, Unicode, _returns=LoginResponse)
    def login(ctx, username, password):
        """
        Simple login simulation. Accepts only username='admin' and password='secret'.
        Returns a token on success.
        """
        if username == 'admin' and password == 'secret':
            # Generate a simple token (uuid + timestamp) for demo purposes only.
            token = f"{uuid.uuid4()}-{int(datetime.utcnow().timestamp())}"
            return LoginResponse(success=True, message='Login successful', token=token)
        return LoginResponse(success=False, message='Invalid credentials', token=None)


# Define the Spyne application
soap_app = Application(
    [LoginService],
    tns='http://example.com/login',
    in_protocol=Soap11(validator='lxml'),
    out_protocol=Soap11()
)

wsgi_app = WsgiApplication(soap_app)


def main(host: str = '127.0.0.1', port: int = 8000):
    with make_server(host, port, wsgi_app) as server:
        print(f"SOAP Login Service running on http://{host}:{port}")
        print(f"WSDL available at http://{host}:{port}/?wsdl")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")


if __name__ == '__main__':
    main()
