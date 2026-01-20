# 🎯 GUIA VISUAL - O QUE FAZER AGORA

## 📂 Sua Pasta Tem Tudo Isso:

```
projeto brendo/
│
├── 🔧 BACKEND (Python FastAPI)
│   ├── main.py                    ← Rodar com "python main.py"
│   ├── requirements.txt           ← Dependências
│   └── Procfile                   ← Deploy config
│
├── 🎨 FRONTEND (Landing Page Completa)
│   ├── templates/
│   │   ├── index.html            ← Sua landing page bonita!
│   │   └── success.html          ← Página pós-compra
│   └── static/                    ← (Opcional) CSS/JS extra
│
├── ⚙️ CONFIGURAÇÃO
│   ├── .env.example              ← Copie para .env
│   ├── .gitignore                ← Ignore arquivos
│   └── app.yaml                  ← Google Cloud config
│
└── 📖 DOCUMENTAÇÃO (SUPER IMPORTANTE!)
    ├── START_HERE.txt            ← ⭐ LEIA PRIMEIRO!
    ├── PROJETO_COMPLETO.txt      ← Resumo visual
    ├── INICIO_RAPIDO.md          ← Overview
    ├── SETUP_RAPIDO.md           ← Como instalar
    ├── TESTE_COMPLETO.md         ← Testar tudo
    ├── DEPLOY_GUIA.md            ← Colocar no ar
    ├── COPYWRITING.md            ← Copy que converte
    ├── DESIGN_OPTIMIZATION.md    ← Cores/imagens
    └── README.md                 ← Docs técnicas
```

---

## ✅ PASSO 1: SETUP (Agora)

### 🖥️ Abra PowerShell

```powershell
# Vá para a pasta
cd "c:\Users\Lenovo\Desktop\projeto brendo"

# Crie ambiente virtual
python -m venv venv

# Ative
venv\Scripts\activate

# Instale dependências
pip install -r requirements.txt
```

**Pronto!** Deve aparecer `(venv)` no prompt.

---

## ✅ PASSO 2: CONFIGURAR STRIPE (1 minuto)

### 1. Obter as chaves

Vá para: https://dashboard.stripe.com/apikeys

Copie:
- **Publishable Key** (começa com `pk_test_`)
- **Secret Key** (começa com `sk_test_`)

### 2. Criar arquivo `.env`

```bash
# Na pasta do projeto:
copy .env.example .env

# Abra o arquivo .env com um editor e cole:
STRIPE_PUBLIC_KEY=pk_test_sua_chave_aqui
STRIPE_SECRET_KEY=sk_test_sua_chave_aqui
SUCCESS_URL=http://localhost:8000/success
CANCEL_URL=http://localhost:8000
APP_ENV=development
```

Salve o arquivo!

---

## ✅ PASSO 3: RODAR LOCALMENTE (1 segundo)

```powershell
python main.py
```

**Pronto!** Você deve ver:

```
INFO:     Application startup complete
INFO:     Uvicorn running on http://0.0.0.0:8000
```

Abra no navegador: **http://localhost:8000** ✨

---

## 🎨 PASSO 4: CUSTOMIZAR (10 minutos)

### Mudar Headline

**Arquivo:** `templates/index.html`  
**Linha:** ~155

Encontre:
```html
<h1>Saia do Vermelho e Tome Controle da Sua Liberdade Financeira</h1>
```

Mude para seu headline!

### Mudar Preço

**Arquivo:** `main.py`  
**Linha:** 41

```python
PRODUCT_PRICE = 4700  # R$ 47.00
```

Mude para:
```python
PRODUCT_PRICE = 9700  # R$ 97.00
```

### Mudar Vídeo YouTube

**Arquivo:** `templates/index.html`  
**Linha:** ~258

```html
<iframe src="https://www.youtube.com/embed/dQw4w9WgXcQ"></iframe>
```

Mude `dQw4w9WgXcQ` para seu Video ID.

### Recarregar Página

```
Ctrl + Shift + R  (força reload)
```

---

## 🧪 PASSO 5: TESTAR CHECKOUT

### Abrir Landing Page

http://localhost:8000

### Clicar em "Acesso Imediato Agora"

### Preencher Checkout

Use cartão de teste (não cobra):
```
Número:   4242 4242 4242 4242
Email:    teste@teste.com
Data:     12/25
CVC:      123
Nome:     TESTE USUARIO
```

### Resultado Esperado

- ✅ Transação aprova
- ✅ Redireciona para `/success`
- ✅ Checkmark animado aparece

---

## 🌐 PASSO 6: FAZER PUSH NO GITHUB

```bash
# Iniciar git
git init

# Adicionar tudo
git add .

# Commit
git commit -m "Initial commit: Landing page financeira"

# Criar branch main
git branch -M main

# Conectar repositório
git remote add origin https://github.com/seu-usuario/landing-page.git

# Push
git push -u origin main
```

---

## 🚀 PASSO 7: FAZER DEPLOY

### Opção 1: Railway.app (Recomendado)

1. Acesse https://railway.app
2. Clique "Start Project"
3. Escolha "Deploy from GitHub"
4. Selecione seu repo
5. Adicione variáveis:
   - `STRIPE_PUBLIC_KEY`
   - `STRIPE_SECRET_KEY`
   - `SUCCESS_URL=https://seu-app.railway.app/success`
6. Deploy automático! 🎉

### Opção 2: Render.com

1. Acesse https://render.com
2. "New Web Service"
3. Conectar GitHub
4. Configurar:
   - Build: `pip install -r requirements.txt`
   - Start: `python main.py`
5. Adicionar variáveis de ambiente
6. Deploy! 🎉

---

## 🎯 CHECKLIST RÁPIDO

- [ ] Pasta do projeto criada
- [ ] Venv ativado
- [ ] `pip install -r requirements.txt` rodou
- [ ] Arquivo `.env` criado com chaves Stripe
- [ ] `python main.py` rodando
- [ ] http://localhost:8000 abre
- [ ] Landing page carrega sem erros
- [ ] Botão CTA funciona
- [ ] Checkout carrega
- [ ] Cartão de teste aprova
- [ ] Redirecionado para `/success`
- [ ] Headline customizado
- [ ] Preço customizado
- [ ] GitHub push feito
- [ ] Deploy em Railway/Render

---

## 📖 SE TIVER DÚVIDA

| Dúvida | Arquivo | Onde |
|--------|---------|------|
| Como instalar? | SETUP_RAPIDO.md | Seção "Setup Inicial" |
| Como customizar cores? | DESIGN_OPTIMIZATION.md | Seção "Customizações de Cores" |
| Como fazer deploy? | DEPLOY_GUIA.md | Seção correspondente |
| Copy que converte? | COPYWRITING.md | Copys prontas |
| Testar tudo? | TESTE_COMPLETO.md | 10 testes com checklist |

---

## 🎊 PARABÉNS!

Você tem tudo pronto para vender! 

**Próximo passo:** Rodar `python main.py` e abrir http://localhost:8000

Boa sorte! 🚀
