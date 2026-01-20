from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import mercadopago
import os
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

# Configurar Mercado Pago
mp = mercadopago.SDK(os.getenv('MERCADO_PAGO_ACCESS_TOKEN', 'TEST-1234567890'))

app = FastAPI(title="Landing Page - Planilha Financeira")

# Middleware CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Servir arquivos estáticos
app.mount("/static", StaticFiles(directory="static"), name="static")

# Variáveis de configuração
PRODUCT_NAME = "Planilha de Controle Financeiro Premium"
PRODUCT_PRICE = 47.00  # R$ 47.00
PRODUCT_CURRENCY = "BRL"


@app.get("/", response_class=HTMLResponse)
async def get_landing_page():
    """Renderiza a página inicial da landing page"""
    with open('templates/index.html', 'r', encoding='utf-8') as f:
        html_content = f.read()
    
    return html_content


@app.post("/create-checkout-session")
async def create_checkout_session():
    """
    Cria uma preferência de pagamento do Mercado Pago
    Retorna a URL de checkout
    """
    try:
        preference_data = {
            "items": [
                {
                    "title": PRODUCT_NAME,
                    "description": "Planilha inteligente de controle financeiro com automação, relatórios e alertas",
                    "quantity": 1,
                    "currency_id": PRODUCT_CURRENCY,
                    "unit_price": PRODUCT_PRICE
                }
            ],
            "payer": {
                "email": "cliente@email.com"
            },
            "back_urls": {
                "success": os.getenv('SUCCESS_URL', 'http://localhost:5000/success'),
                "failure": os.getenv('CANCEL_URL', 'http://localhost:5000'),
                "pending": os.getenv('CANCEL_URL', 'http://localhost:5000')
            },
            "auto_return": "approved",
            "notification_url": os.getenv('NOTIFICATION_URL', 'http://localhost:5000/webhook')
        }
        
        preference_response = mp.preference().create(preference_data)
        
        if preference_response["status"] == 201:
            return JSONResponse(
                status_code=200,
                content={"checkoutUrl": preference_response["response"]["init_point"]}
            )
        else:
            raise HTTPException(status_code=400, detail="Erro ao criar preferência de pagamento")
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao criar sessão: {str(e)}")


@app.get("/success")
async def success():
    """Página de sucesso após pagamento"""
    with open('templates/success.html', 'r', encoding='utf-8') as f:
        return HTMLResponse(content=f.read())


@app.post("/webhook")
async def webhook(request: Request):
    """Webhook para notificações de pagamento do Mercado Pago"""
    try:
        body = await request.json()
        
        # Aqui você pode processar a notificação
        # Por exemplo: enviar email, atualizar banco de dados, etc.
        
        return JSONResponse(
            status_code=200,
            content={"message": "Notificação recebida"}
        )
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )


@app.get("/health")
async def health_check():
    """Health check para monitoramento"""
    return {
        "status": "healthy",
        "service": "Landing Page - Planilha Financeira",
        "payment_provider": "Mercado Pago"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=int(os.getenv('PORT', 5000)),
        reload=os.getenv('APP_ENV') == 'development'
    )
