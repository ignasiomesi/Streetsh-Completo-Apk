from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from transbank.webpay.webpay_plus.transaction import Transaction, WebpayOptions
from transbank.common.integration_type import IntegrationType

app = FastAPI()

# Usamos las credenciales oficiales de prueba del SDK
commerce_code = "597055555532"
api_key = "579B532A7440BB0C9079DED94D31EA1615BACEB56610332264630D42D0A36B1C"
integration_type = IntegrationType.TEST

options = WebpayOptions(commerce_code, api_key, integration_type)
tx = Transaction(options)

@app.get("/create")
async def create_transaction():
    buy_order = "orden12345"
    session_id = "sesion12345"
    amount = 1000
    return_url = "http://localhost:8000/commit"

    response = tx.create(buy_order, session_id, amount, return_url)
    return RedirectResponse(response['url'] + '?token_ws=' + response['token'])

@app.get("/commit")
async def commit_transaction(token_ws: str):
    result = tx.commit(token_ws)
    return {
        "status": result['status'],
        "amount": result['amount'],
        "buy_order": result['buy_order'],
        "card_detail": result['card_detail']
    }
