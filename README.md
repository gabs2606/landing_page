# 🎯 Landing Page - Planilha de Controle Financeiro

Uma landing page profissional, otimizada para conversão, para vender uma planilha de controle financeiro. Desenvolvida com FastAPI, Tailwind CSS e integração com Stripe.

## 🚀 Características

✅ **Design Premium Dark Mode** - Interface moderna e profissional com gradientes e efeitos glassmorphism
✅ **Otimizado para Conversão (CRO)** - Headline impactante, CTA pulsante, prova social e garantia
✅ **Mobile First** - Responsivo em todos os dispositivos
✅ **Integração Stripe** - Checkout fluido com Cartão de Crédito e Pix
✅ **FastAPI Backend** - API rápida e moderna em Python
✅ **Zero Jitter** - Uso de Tailwind CDN e Alpine.js para máxima performance
✅ **Segurança** - Variáveis de ambiente protegidas com .env

## 📋 Seções da Landing Page

1. **Navigation** - Menu sticky com CTA
2. **Hero Section** - Headline em gradiente, sub-headline e CTA dual
3. **Social Proof** - Avaliações, garantia de 7 dias e ícones de segurança
4. **Video VSL** - Container responsivo 16:9 para vídeo de demonstração
5. **Benefícios** - 3 colunas com ícones e descrições
6. **Garantia** - Seção destacada com badge de segurança
7. **Testimoniais** - 3 depoimentos com avaliações 5 estrelas
8. **CTA Final** - Call to action principal com preço e botão de checkout
9. **FAQ** - Perguntas frequentes com accordion interativo
10. **Footer** - Links de privacidade, termos e contato

## 🛠️ Stack Técnico

### Backend
- **FastAPI** - Framework web Python moderno
- **Stripe SDK** - Integração com pagamentos
- **Python-dotenv** - Gerenciamento de variáveis de ambiente

### Frontend
- **HTML5** - Semântico e acessível
- **Tailwind CSS** - Utility-first CSS framework
- **Alpine.js** - Interatividade leve e reativa
- **Stripe.js** - Cliente JavaScript do Stripe

## 📦 Instalação

### 1. Clonar o repositório
```bash
git clone https://github.com/seu-usuario/landing-page-financeira.git
cd landing-page-financeira
```

### 2. Criar ambiente virtual
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependências
```bash
pip install -r requirements.txt
```

### 4. Configurar variáveis de ambiente
```bash
# Copiar arquivo de exemplo
cp .env.example .env

# Editar .env com suas credenciais do Stripe
# STRIPE_PUBLIC_KEY=pk_test_seu_public_key
# STRIPE_SECRET_KEY=sk_test_seu_secret_key
```

### 5. Executar o servidor
```bash
python main.py
```

O servidor estará disponível em `http://localhost:8000`

## 🔑 Obter Chaves do Stripe

1. Acesse [stripe.com](https://stripe.com) e crie uma conta
2. Vá para Dashboard → Developers → API Keys
3. Copie a **Publishable Key** para `STRIPE_PUBLIC_KEY`
4. Copie a **Secret Key** para `STRIPE_SECRET_KEY`
5. Configure as URLs de retorno em Webhook Settings:
   - Success: `https://seu-dominio.com/success`
   - Cancel: `https://seu-dominio.com`

## 📝 Customização

### Alterar Preço
Edite em `main.py`:
```python
PRODUCT_PRICE = 4700  # R$ 47.00 em centavos
```

### Alterar Nome do Produto
```python
PRODUCT_NAME = "Seu Nome de Produto"
```

### Customizar Cores
As cores estão definidas em `templates/index.html` usando Tailwind:
- Cor primária: `emerald` (verde esmeralda)
- Cor secundária: `cyan` (azul ciano)

Para mudar, substitua as classes Tailwind:
```html
bg-emerald-500 → bg-blue-500
text-cyan-400 → text-orange-400
```

### Adicionar Seu Vídeo
Em `templates/index.html`, encontre:
```html
<iframe src="https://www.youtube.com/embed/dQw4w9WgXcQ"></iframe>
```

Substitua pelo ID do seu vídeo YouTube ou link do Vimeo.

## 🚢 Deploy

### Railway.app (Recomendado)

1. Criar conta em [railway.app](https://railway.app)
2. Conectar seu repositório GitHub
3. Railway detecta automaticamente como um projeto Python
4. Configurar variáveis de ambiente no painel
5. Deploy automático após push

### Render.com

1. Criar conta em [render.com](https://render.com)
2. Criar novo Web Service
3. Conectar repositório GitHub
4. Build Command: `pip install -r requirements.txt`
5. Start Command: `python main.py`
6. Configurar variáveis de ambiente
7. Deploy

### Vercel (Com limitações)

Vercel não suporta Python nativamente, mas você pode usar a opção "Serverless Functions" com adaptadores.

## 📊 Monitoramento

### Health Check
```bash
curl http://localhost:8000/health
```

### Ver Logs
```bash
# Local
tail -f logs/app.log

# Railway
railway logs --follow

# Render
Veja no painel de Logs
```

## 🔒 Segurança

- ✅ Chaves secretas armazenadas em .env (nunca commitar!)
- ✅ HTTPS forçado em produção
- ✅ CORS configurado apenas para domínios autorizados
- ✅ Validação de requisições POST
- ✅ Erro handling robusto

## 🎨 Otimizações CRO

1. **Headline com Gradiente** - Atrai atenção imediatamente
2. **Sub-headline Removendo Objeção** - "Menos de 5 minutos por dia"
3. **CTA Pulsante** - Botão chamativo com animação
4. **Prova Social** - Avaliações, garantia e depoimentos reais
5. **Urgência** - Badge "7 dias de garantia"
6. **Vídeo VSL** - Vídeo demonstrativo 90 segundos
7. **Múltiplas CTAs** - Em hero, após vídeo e no final
8. **FAQ Accordion** - Remove objeções comuns
9. **Preço Transparente** - Mostra parcelamento
10. **Mobile Responsivo** - 60% do tráfego é mobile

## 📈 Métricas para Acompanhar

- Taxa de clique no CTA (CTR)
- Taxa de conversão (visitantes → compradores)
- Tempo médio na página
- Bounce rate
- Origem do tráfego
- Dispositivos mais usados

Use Google Analytics 4 para integração:
```html
<!-- Adicione em templates/index.html antes de </head> -->
<script async src="https://www.googletagmanager.com/gtag/js?id=GA_ID"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'GA_ID');
</script>
```

## 🐛 Troubleshooting

### Erro: "STRIPE_SECRET_KEY not found"
- Verifique se o arquivo .env existe
- Confirme que as variáveis estão corretas
- Reinicie o servidor após editar .env

### Erro: "Stripe API key is invalid"
- Confirme que você copiou a chave correta
- Use chaves de teste (pk_test_ e sk_test_)
- Chaves de produção começam com pk_live_ e sk_live_

### Checkout não carrega
- Verifique a chave pública do Stripe
- Confirme que está usando HTTPS em produção
- Verifique o console do navegador para erros

## 📞 Suporte

Para dúvidas ou sugestões, abra uma issue no repositório ou entre em contato.

## 📄 Licença

Este projeto é fornecido como está. Você pode usar livremente para seus projetos.

---

**Made with ❤️ for your financial success**
