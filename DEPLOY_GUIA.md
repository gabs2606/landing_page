# 🚀 GUIA COMPLETO DE DEPLOY

## Opção 1: Railway.app (⭐ RECOMENDADO)

### Por que Railway?
- Deploy automático do GitHub
- Suporte nativo a Python
- Começar grátis
- Muito rápido e confiável

### Passo a Passo

#### 1️⃣ Preparar Repositório GitHub

```bash
# Na pasta do projeto
git init
git add .
git commit -m "Initial commit: Landing page financeira"
git branch -M main
git remote add origin https://github.com/seu-usuario/landing-page-financeira.git
git push -u origin main
```

#### 2️⃣ Criar Conta no Railway

1. Acesse https://railway.app
2. Clique em "Start Project"
3. Escolha "Deploy from GitHub"
4. Autorize o Railway acessar sua conta GitHub
5. Selecione o repositório `landing-page-financeira`

#### 3️⃣ Configurar Variáveis de Ambiente

No painel do Railway:
1. Vá para "Variables"
2. Adicione:

```
STRIPE_PUBLIC_KEY=pk_test_seu_public_key
STRIPE_SECRET_KEY=sk_test_seu_secret_key
SUCCESS_URL=https://seu-dominio-railway.up.railway.app/success
CANCEL_URL=https://seu-dominio-railway.up.railway.app
APP_ENV=production
PORT=8000
```

#### 4️⃣ Deploy

O Railway detectará automaticamente que é um projeto Python e fará:
- Instalar `requirements.txt`
- Rodar `python main.py`
- Expor na URL pública

**Pronto! Seu site está no ar! 🎉**

#### 5️⃣ Adicionar Domínio Customizado (Opcional)

1. Compre um domínio em registrador (GoDaddy, Namecheap, etc)
2. No Railway, vá em "Domains"
3. Clique em "Add Domain"
4. Coloque seu domínio (ex: seu-dominio.com.br)
5. Siga as instruções para mudar os nameservers

---

## Opção 2: Render.com

### Por que Render?
- Interface simples
- Deploy via GitHub
- Plano gratuito generoso
- Suporte 24/7

### Passo a Passo

#### 1️⃣ Criar Conta

1. Acesse https://render.com
2. Clique em "Sign Up"
3. Conecte com GitHub ou email

#### 2️⃣ Criar Web Service

1. Clique em "New +"
2. Selecione "Web Service"
3. Autorize Render acessar GitHub
4. Selecione o repositório
5. Preencha com:
   - **Name:** `landing-page-financeira`
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python main.py`
   - **Free Plan:** Sim (começar grátis)

#### 3️⃣ Configurar Variáveis

Em "Environment":

```
STRIPE_PUBLIC_KEY=pk_test_seu_public_key
STRIPE_SECRET_KEY=sk_test_seu_secret_key
SUCCESS_URL=https://landing-page-financeira.onrender.com/success
CANCEL_URL=https://landing-page-financeira.onrender.com
APP_ENV=production
```

#### 4️⃣ Deploy

Clique em "Create Web Service" e aguarde ~5 minutos.

URL pública será algo como: https://landing-page-financeira.onrender.com

---

## Opção 3: Heroku (Migrado para Pagamento)

> ⚠️ Heroku removeu o plano gratuito em 2022. Agora é pago desde o início.

Se ainda quiser usar:

1. `pip install heroku`
2. `heroku login`
3. `heroku create seu-app-name`
4. `heroku config:set STRIPE_PUBLIC_KEY=pk_test_...`
5. `git push heroku main`

---

## Opção 4: Vercel (Com Adaptador Python)

Vercel é mais para front-end, mas dá para funcionar:

1. `npm install -g vercel`
2. `vercel`
3. Siga o wizard

⚠️ Pode ser mais complexo que as opções acima.

---

## ✅ Checklist Pré-Deploy

Antes de fazer deploy, certifique-se que:

- [ ] `.env` NÃO está no repositório (use `.env.example`)
- [ ] `__pycache__` e `venv` estão em `.gitignore`
- [ ] `main.py` usa `os.getenv('PORT', 8000)` para porta dinâmica
- [ ] Testar localmente: `python main.py` + acesso a http://localhost:8000
- [ ] Botão de checkout funciona (não precisa pagar)
- [ ] Testar em mobile (responsivo?)

---

## 🧪 Testar Seu Deploy

1. Abra sua URL pública
2. Verifique se carrega sem erros (F12 → Console)
3. Teste o botão de CTA (não precisa completar pagamento)
4. Verifique a página de sucesso
5. Teste em celular/tablet

---

## 🔧 Troubleshooting Deploy

### "Port already in use"
No código, mudamos para:
```python
port=int(os.getenv('PORT', 8000))
```
Então a plataforma passa a porta dinamicamente. ✅

### "Module not found: stripe"
```bash
pip install -r requirements.txt
```

### "STRIPE_PUBLIC_KEY not found"
Confirme que variáveis foram adicionadas na plataforma.

### "500 Internal Server Error"
1. Verifique os logs (cada plataforma mostra diferente)
2. Confirme variáveis de ambiente
3. Testar localmente antes de fazer push

---

## 📈 Monitorar Após Deploy

### Railway
Dashboard → "Logs" → visualizar erros em tempo real

### Render
Dashboard → "Logs" → mesmo estilo do Railway

### Otimizar Performance
- Adicionar cache na resposta HTML
- Minificar CSS/JS
- Usar CDN para imagens (Cloudinary, Imgix)

---

## 💰 Custos Estimados

| Plataforma | Custo | Ideal Para |
|------------|-------|-----------|
| Railway | $5/mês | Projetos pequenos |
| Render | Gratuito + $7/mês | Hobbies |
| Heroku | $7/mês+ | Apps complexas |
| AWS | Variável | Escala grande |

**Recomendação:** Comece com Railway ou Render no plano gratuito para testar.

---

## 🎯 Próximos Passos Após Deploy

1. **Validar Domínio:** Adicionar domínio custom
2. **HTTPS:** Ambas plataformas fornecem SSL gratis
3. **Monitorar:** Adicionar Google Analytics / Hotjar
4. **Email:** Integrar com Mailchimp/Brevo
5. **Chat:** Adicionar widget de chat (Crisp)
6. **Ads:** Configurar pixel do Facebook/Google

---

**Sucesso no lançamento! 🚀**
