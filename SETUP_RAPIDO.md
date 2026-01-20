# ⚡ Guia Rápido de Setup e Customização

## 🚀 Setup Inicial (5 minutos)

### 1. Clonar e Instalar
```bash
# Abrir PowerShell/Terminal na pasta do projeto
cd c:\Users\Lenovo\Desktop\projeto brendo

# Criar venv
python -m venv venv
venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt
```

### 2. Configurar Stripe
1. Acesse https://stripe.com/dashboard
2. Vá em Developers → API Keys
3. Copie sua **Publishable Key** (pk_test_...)
4. Copie sua **Secret Key** (sk_test_...)
5. Crie arquivo `.env` na raiz:

```
STRIPE_PUBLIC_KEY=pk_test_seu_public_key_aqui
STRIPE_SECRET_KEY=sk_test_seu_secret_key_aqui
SUCCESS_URL=http://localhost:8000/success
CANCEL_URL=http://localhost:8000
APP_ENV=development
PORT=8000
```

### 3. Rodar Localmente
```bash
python main.py
```

Abrir http://localhost:8000 no navegador

---

## 🎨 Customizações Principais

### 📝 Alterar Headline
**Arquivo:** `templates/index.html`
**Linha:** ~155

Encontre:
```html
<h1 class="text-5xl sm:text-6xl lg:text-7xl font-bold mb-6 leading-tight gradient-text text-glow">
    Saia do Vermelho e Tome Controle da Sua Liberdade Financeira
</h1>
```

Substitua pelo seu headline impactante.

### 💰 Alterar Preço
**Arquivo:** `main.py`
**Linha:** ~41

```python
PRODUCT_PRICE = 4700  # R$ 47.00 em centavos
```

Mude para:
```python
PRODUCT_PRICE = 9700  # R$ 97.00 em centavos
```

### 🎬 Adicionar Seu Vídeo
**Arquivo:** `templates/index.html`
**Linha:** ~258

Encontre:
```html
<iframe 
    src="https://www.youtube.com/embed/dQw4w9WgXcQ?controls=1&modestbranding=1" 
```

Mude para:
```html
<iframe 
    src="https://www.youtube.com/embed/SEU_VIDEO_ID?controls=1&modestbranding=1" 
```

**Como pegar o ID do vídeo:**
- YouTube: https://www.youtube.com/watch?v=**dQw4w9WgXcQ** → ID é `dQw4w9WgXcQ`
- Vimeo: Colar o link direto do Vimeo

### 🎨 Alterar Cores
**Arquivo:** `templates/index.html`

As cores principais são definidas com classes Tailwind:
- Cor primária (verde): `emerald` → mude para `blue`, `red`, `purple`, etc
- Cor secundária (azul): `cyan` → mude para `orange`, `pink`, etc

**Exemplo - Mudar para roxo e rosa:**
```bash
# Procure por estas classes e substitua:
bg-emerald-500 → bg-purple-500
text-cyan-400 → text-pink-400
border-emerald-500 → border-purple-500
```

### 📧 Alterar Email de Suporte
**Arquivo:** `templates/index.html`
**Linha:** ~467

Encontre:
```html
<a href="mailto:suporte@exemplo.com" class="inline-block px-6 py-2 bg-emerald-500...">
```

Mude para seu email.

### 🏢 Alterar Nome da Empresa
**Arquivo:** `templates/index.html`
**Linha:** ~90

Encontre:
```html
<div class="text-2xl font-bold">
    <span class="gradient-text">Finanças</span>
</div>
```

Mude o nome ou logo.

---

## 📊 Customizações Avançadas

### Adicionar Google Analytics
**Arquivo:** `templates/index.html`
Adicione antes de `</head>`:

```html
<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXX"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-XXXXXXX');
</script>
```

Substitua `G-XXXXXXX` pelo seu ID do Google Analytics.

### Adicionar Pixel do Facebook
**Arquivo:** `templates/index.html`
Adicione antes de `</body>`:

```html
<script>
  !function(f,b,e,v,n,t,s)
  {if(f.fbq)return;n=f.fbq=function(){n.callMethod?
  n.callMethod.apply(n,arguments):n.queue.push(arguments)};
  if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
  n.queue=[];t=b.createElement(e);t.async=!0;
  t.src=v;s=b.getElementsByTagName(e)[0];
  s.parentNode.insertBefore(t,s)}(window, document,'script',
  'https://connect.facebook.net/en_US/fbevents.js');
  fbq('init', 'SEU_PIXEL_ID');
  fbq('track', 'PageView');
</script>
<noscript><img height="1" width="1" style="display:none"
  src="https://www.facebook.com/tr?id=SEU_PIXEL_ID&ev=PageView&noscript=1"
/></noscript>
```

### Adicionar Chat Widget (Crisp)
**Arquivo:** `templates/index.html`
Adicione antes de `</body>`:

```html
<script type="text/javascript">
  window.$crisp=[];window.CRISP_WEBSITE_ID="XXXXXXXX";
  (function(){
    d=document;s=d.createElement("script");
    s.src="https://client.crisp.chat/l.js";
    s.async=1;
    d.getElementsByTagName("head")[0].appendChild(s);
  })();
</script>
```

---

## 🚀 Deploy no Railway (Recomendado)

1. **Criar conta:** https://railway.app (Connect GitHub)
2. **Conectar repositório:** Selecione seu repo
3. **Variaveis de Ambiente:**
   - Railway detecta `requirements.txt` automaticamente
   - Ir em "Variables" e adicionar:
     - `STRIPE_PUBLIC_KEY`
     - `STRIPE_SECRET_KEY`
     - `SUCCESS_URL` (https://seu-dominio.com/success)
     - `CANCEL_URL` (https://seu-dominio.com)
4. **Deploy:** Clique em "Deploy" (automático a cada push)

## 🚀 Deploy no Render.com

1. **Criar conta:** https://render.com
2. **New Web Service** → Conectar GitHub
3. **Configuração:**
   - Name: `landing-page-financeira`
   - Build: `pip install -r requirements.txt`
   - Start: `python main.py`
4. **Environment:** Adicionar variáveis de ambiente
5. **Deploy**

---

## ✅ Checklist Antes de Ir ao Ar

- [ ] Testar em http://localhost:8000
- [ ] Headline e sub-headline customizados
- [ ] Preço correto em centavos
- [ ] Vídeo YouTube/Vimeo funcionando
- [ ] Email de suporte correto
- [ ] Cores combinam com sua marca
- [ ] Testar checkout (use card 4242 4242 4242 4242)
- [ ] Variáveis de ambiente configuradas
- [ ] Domínio custom configurado
- [ ] SSL/HTTPS ativado
- [ ] URLs de sucesso/cancelamento corretas

---

## 🧪 Testar Checkout Localmente

1. Abra http://localhost:8000
2. Clique em "Acesso Imediato Agora"
3. Use cartão de teste:
   - Número: `4242 4242 4242 4242`
   - Data: `12/25` (qualquer mês/ano futuro)
   - CVC: `123` (qualquer número)
4. Você será redirecionado para `/success`

---

## 📞 Troubleshooting

**Erro: "STRIPE_PUBLIC_KEY not found"**
- Confirme que .env existe na raiz
- Rode `pip install python-dotenv`
- Reinicie o servidor

**Erro: "Module not found: stripe"**
- Rode `pip install stripe`

**Página em branco**
- Verifique o console (F12)
- Confirme se main.py está rodando
- Tente http://localhost:8000/health

---

## 💡 Dicas Pro

1. **A/B Testing:** Crie 2 versões da página e teste qual converte mais
2. **Email List:** Integre Mailchimp antes do checkout para capturar emails
3. **Retargeting:** Configure pixel do Facebook para anúncios de retargeting
4. **Hotjar:** Integre Hotjar para ver heatmaps e gravações de usuários
5. **Live Chat:** Adicione Crisp ou Intercom para suporte em tempo real

---

**Sucesso na venda! 🎯**
