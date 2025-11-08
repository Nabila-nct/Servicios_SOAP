from zeep import Client

# --- Cliente 1: Conexión al servicio de Temperatura ---
try:
    temp_wsdl = 'http://localhost:8080/?wsdl'
    temp_client = Client(temp_wsdl)
    print("Conectado al servicio de Temperatura.")

    # Prueba de temperatura
    result_f = temp_client.service.celsius_to_fahrenheit(celsius=100.0)
    print(f"Prueba Temp (100 C -> F): {result_f}")

except Exception as e:
    print(f"Error al conectar con TempService: {e}")


# --- Cliente 2: Conexión al servicio de Login ---
try:
    login_wsdl = 'http://localhost:8081/?wsdl'
    login_client = Client(login_wsdl)
    print("Conectado al servicio de Login.")

    # Prueba de login
    login_ok = login_client.service.login(username='admin', password='1234')
    print(f"Prueba Login (admin): {login_ok}")

except Exception as e:
    print(f"Error al conectar con LoginService: {e}")