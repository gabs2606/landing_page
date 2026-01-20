# 🧪 GUIA DE TESTES - Checklist Completo

## ✅ Antes de Rodar

```bash
# Confirme que está na pasta correta
cd "c:\Users\Lenovo\Desktop\projeto brendo"

# Confirme que tem venv ativado
venv\Scripts\activate

# Confirme que tem requirements instalados
pip list | findstr fastapi stripe
```

---

## 🎯 Teste 1: Setup Inicial

### ✓ Criar e Ativar Venv
```bash
python -m venv venv
venv\Scripts\activate
```
**Resultado esperado:** Prompt muda para `(venv) C:\...>`

### ✓ Instalar Dependências
```bash
pip install -r requirements.txt
```
**Resultado esperado:** Todos os pacotes instalados com sucesso

### ✓ Criar Arquivo .env
```bash
# Copie .env.example para .env
copy .env.example .env

# Edite .env com suas chaves Stripe (use um editor)
# Importantes: STRIPE_PUBLIC_KEY e STRIPE_SECRET_KEY
```
**Resultado esperado:** Arquivo `.env` existe e tem suas chaves

---

## 🚀 Teste 2: Rodar o Servidor

### ✓ Iniciar FastAPI
```bash
python main.py
```
**Resultado esperado:**
```
INFO:     Application startup complete
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### ✓ Verificar Health Check
Abra outra aba do PowerShell:
```bash
curl http://localhost:8000/health
```
**Resultado esperado:**
```json
{"status":"healthy","service":"Landing Page - Planilha Financeira"}
```

### ✓ Acessar Landing Page
Abra no navegador:
```
http://localhost:8000
```
**Resultado esperado:**
- Página carrega sem erros
- Headline em gradiente (verde/azul)
- Botões clickáveis
- Sem erros no console (F12)

---

## 🎨 Teste 3: Frontend

### ✓ Responsividade
1. Abra F12 (DevTools)
2. Clique no ícone de celular (Device Toggle)
3. Escolha iPhone SE / Pixel 3

**Checklist:**
- [ ] Texto é legível em 375px
- [ ] Botões não ficam muito próximos
- [ ] Imagens/vídeo responsivos
- [ ] Sem scroll horizontal

### ✓ Navegação
1. Clique em "Começar Agora" (botão nav)
2. Deve scrollar para seção #cta

**Checklist:**
- [ ] Smooth scroll funciona
- [ ] Página sobe até a seção correta
- [ ] Nav fica sticky ao rolar

### ✓ Vídeo
1. Role até seção "Veja Como Funciona"
2. Confirme que iframe carrega

**Checklist:**
- [ ] Vídeo é responsivo 16:9
- [ ] Play button funciona
- [ ] Bordas arredondadas aparecem

### ✓ Botões
1. Clique em "Acesso Imediato Agora" (hero)
2. Clique em "Ver Demonstração"
3. Clique em "Quero meu acesso AGORA" (pós-vídeo)

**Checklist:**
- [ ] Botões scrollam para seção correta
- [ ] Animação pulse no botão principal
- [ ] Hover effect funciona
- [ ] Nenhum erro no console

### ✓ Accordion FAQ
1. Clique em primeira FAQ
2. Deve expandir/contraír

**Checklist:**
- [ ] Texto expande suavemente
- [ ] Ícone + vira −
- [ ] Clique novamente para fechar
- [ ] Só 1 accordion aberto por vez

---

## 💳 Teste 4: Checkout Stripe

### ✓ Preparação
1. Copie sua **Publishable Key** do Stripe
2. Verifique que está em `.env` com chave correta
3. Recarregue página se estiver aberta

### ✓ Iniciar Checkout
1. Clique em "Garantir Meu Acesso Agora"
2. Deve aparecer "Preparando seu checkout..."
3. Depois carregar a página de checkout do Stripe

**Resultado esperado:**
- Página do Stripe carrega
- Mostra produto "Planilha de Controle Financeiro Premium"
- Mostra preço R$ 47.00
- Mostra opções: Cartão, Débito, Pix

### ✓ Testar com Cartão de Teste
```
Número:   4242 4242 4242 4242
Email:    seu@email.com
Data:     12/25
CVC:      123
Nome:     TESTE USUARIO
```

1. Preencha os dados
2. Clique "Pagar"
3. Aguarde 3-5 segundos

**Resultado esperado:**
- Transação realizada com sucesso
- Redirecionado para http://localhost:8000/success
- Página de sucesso mostra checkmark animado

### ✓ Testar Erro de Cartão
Use cartão inválido:
```
Número:   4000 0000 0000 0002
```

**Resultado esperado:**
- Mensagem de erro "Seu cartão foi recusado"
- Volta para formulário

### ✓ Testar Cancelamento
1. Volte ao checkout
2. Clique em "Voltar para o site"
3. Deve ir para http://localhost:8000

**Resultado esperado:**
- Redirecionado para página inicial
- Sem erros

---

## 🔐 Teste 5: Segurança

### ✓ Variáveis de Ambiente Não Expostas
1. Abra F12 → Network
2. Verifique requisições para `/create-checkout-session`
3. Procure por "sk_test" em response

**Resultado esperado:**
- Secret key NUNCA aparece em response
- Só sessionId é retornado

### ✓ CORS
```bash
# Teste requisição de origem diferente
curl -H "Origin: https://outro-site.com" http://localhost:8000
```

**Resultado esperado:**
- Funciona sem error (CORS permitido)

### ✓ Validação
1. Abra DevTools → Console
2. Execute:
```javascript
// Tente enviar request vazia
fetch('/create-checkout-session', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({})
})
```

**Resultado esperado:**
- Retorna erro apropriado (não crash)

---

## 📊 Teste 6: Analytics & Tracking

### ✓ Console Limpo
1. F12 → Console
2. Recarregue página
3. Procure por erros (vermelho)

**Resultado esperado:**
- Nenhum erro/warning relacionado ao código
- Warnings de navegador são OK (CSP, etc)

### ✓ Imagens Carregam
1. F12 → Network → Img
2. Recarregue página
3. Verifique imagens do Unsplash

**Resultado esperado:**
- Imagens carregam com status 200
- Nenhuma quebrada (404)

### ✓ CDNs Funcionam
1. F12 → Network → Fetch/XHR
2. Verifique requisições para:
   - cdn.tailwindcss.com
   - cdn.jsdelivr.net (Alpine)
   - js.stripe.com

**Resultado esperado:**
- Todas com status 200
- Carregam rapidamente

---

## 🎯 Teste 7: Performance

### ✓ Page Load Time
```bash
# Use ferramenta como:
# - F12 → Performance → Record
# - Ou: https://pagespeed.web.dev/
```

**Meta:**
- First Contentful Paint: < 2s
- Largest Contentful Paint: < 3s
- Total: < 5s

### ✓ Lighthouse
1. F12 → Lighthouse
2. Clique "Analyze page load"

**Metas:**
- Performance: > 80
- Accessibility: > 80
- Best Practices: > 80
- SEO: > 80

---

## 📱 Teste 8: Mobile

### ✓ iPhone SE (375px)
1. F12 → Device Emulation → iPhone SE
2. Teste todos os botões
3. Verifique touch targets (min 44px)

**Checklist:**
- [ ] Texto legível
- [ ] Botões clicáveis
- [ ] Sem scroll horizontal
- [ ] Vídeo responsivo

### ✓ iPad (768px)
1. Mude para iPad
2. Verifique layout tablet
3. Teste orientação horizontal

**Checklist:**
- [ ] Layout se adapta
- [ ] Não fica muito grande
- [ ] Espaçamento OK

### ✓ Desktop (1920px)
1. Mude para tela cheia
2. Verifique não fica muito largo

**Checklist:**
- [ ] max-width (6xl) respeitado
- [ ] Espaçamento OK
- [ ] Imagens não distorcem

---

## 🔄 Teste 9: Fluxo Completo do Usuário

### Cenário 1: Novo Usuário
1. Abra http://localhost:8000
2. Leia headline
3. Clique "Ver Demonstração"
4. Veja vídeo
5. Clique "Quero meu acesso AGORA"
6. Preencha checkout
7. Chegue em `/success`
8. Leia próximos passos

**Tempo esperado:** 2-3 minutos

### Cenário 2: Usuário Hesitante
1. Abra landing
2. Role até FAQ
3. Expanda "Não vou usar"
4. Leia resposta
5. Volte e clique CTA

**Resultado esperado:**
- FAQ responde objeções
- Usuário convencido

### Cenário 3: Mobile First
1. Abra em celular/tablet
2. Repita cenário 1

**Resultado esperado:**
- Tudo funciona em mobile
- Sem scroll horizontal

---

## 🎨 Teste 10: Customizações

### ✓ Mudar Preço
1. Edite `main.py` linha 41: `PRODUCT_PRICE = 9700`
2. Recarregue página
3. Confirma que preço mudou em CTA

**Resultado esperado:** Preço atualizado

### ✓ Mudar Headline
1. Edite `templates/index.html` linha ~155
2. Recarregue página
3. Confirma que aparece novo headline

**Resultado esperado:** Novo texto no topo

### ✓ Mudar Cores
1. Edite `templates/index.html`
2. Mude `bg-emerald-500` para `bg-blue-500`
3. Recarregue página
4. Confirma que cor mudou

**Resultado esperado:** Botão/elementos em nova cor

### ✓ Mudar Vídeo
1. Pegue ID de vídeo YouTube (ex: abc123)
2. Edite `templates/index.html` linha ~258
3. Mude src para seu vídeo
4. Recarregue página
5. Confirma que vídeo mudou

**Resultado esperado:** Novo vídeo aparece

---

## 📝 Checklist Final

```
ANTES DE DEPLOY:

Frontend
  [ ] Página carrega sem erros
  [ ] Responsivo em mobile/tablet/desktop
  [ ] Headline customizado
  [ ] Preço correto
  [ ] Vídeo carregando
  [ ] Todas as cores OK
  [ ] Sem typos

Backend
  [ ] Servidor roda sem erro
  [ ] Health check retorna sucesso
  [ ] Variáveis de ambiente carregam
  [ ] .env não está no git

Checkout
  [ ] Cartão de teste funciona
  [ ] Redirecionamento a /success OK
  [ ] Email configurado
  [ ] Garantia visível

SEO/Analytics (Opcional)
  [ ] Favicon configurado
  [ ] Meta tags OK
  [ ] Open Graph OK

Performance
  [ ] PageSpeed > 80
  [ ] Load time < 3s
  [ ] Lighthouse scores OK

Segurança
  [ ] Secret keys não expostas
  [ ] CORS configurado
  [ ] Validação de input OK
  [ ] HTTPS em produção
```

---

## 🚀 Após Passar nos Testes

1. ✅ Fazer push pro GitHub
2. ✅ Deploy em Railway/Render
3. ✅ Testar URL pública
4. ✅ Configurar domínio
5. ✅ Adicionar analytics
6. ✅ VENDER! 💰

---

**Sucesso nos testes! 🎯**
