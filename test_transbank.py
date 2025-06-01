from transbank.webpay.webpay_plus.transaction import Transaction, WebpayOptions
from transbank.common.integration_type import IntegrationType

commerce_code = '597055555532'
api_key = '597055555555555555555555555555150'
integration_type = IntegrationType.TEST

tx = Transaction(WebpayOptions(commerce_code, api_key, integration_type))

try:
    response = tx.create("orden123", "sesion123", 1000, "http://localhost:8000/commit")
    print("Transacción creada con éxito:", response)
except Exception as e:
    print("Error:", e)
