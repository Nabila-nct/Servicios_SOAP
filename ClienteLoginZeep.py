from zeep import Client

WSDL_URL = 'http://127.0.0.1:8000/?wsdl'

client = Client(wsdl=WSDL_URL)

print("Probando login válido (admin / secret):")
resp_ok = client.service.login('admin', 'secret')
print(resp_ok)
print(f"success={resp_ok.success} message={resp_ok.message} token={resp_ok.token}")

print("\nProbando login inválido (user / bad):")
resp_fail = client.service.login('user', 'bad')
print(resp_fail)
print(f"success={resp_fail.success} message={resp_fail.message} token={resp_fail.token}")
