# 🚀 GUIA GITHUB - Passo a Passo Visual

## ✅ Parte 1: Já Feita (No Seu Computador)

```bash
✓ Git inicializado
✓ Primeiro commit feito
✓ .gitignore configurado (não vai subir .env)
```

---

## 📝 Parte 2: Criar Repositório no GitHub

### 2.1 - Acessar GitHub
1. Abra: **https://github.com**
2. Login com sua conta
   - Se não tem, crie em: https://github.com/signup

### 2.2 - Criar Novo Repositório
1. Clique no **"+"** (canto superior direito)
2. Selecione **"New repository"**

### 2.3 - Preencher Informações

```
Repository name:    landing-page-financeira
Description:        Landing page de alta conversão para vender 
                   Planilha de Controle Financeiro - Integrado 
                   com Mercado Pago
Public/Private:     Public (para poder fazer deploy fácil)
Add a README:       NÃO (já temos um)
.gitignore:         NÃO (já temos um)
License:            Pode deixar em branco
```

### 2.4 - Clicar em "Create repository"

---

## 💻 Parte 3: Fazer Push do Código

Após criar o repositório, GitHub mostrará uma tela com:

```
…or push an existing repository from the command line
```

Você vai ver 3 linhas tipo:

```bash
git remote add origin https://github.com/SEU_USERNAME/landing-page-financeira.git
git branch -M main
git push -u origin main
```

### Copie e cole essas 3 linhas no PowerShell:

1. Abra PowerShell na pasta do projeto
2. Cole e execute:

```bash
git remote add origin https://github.com/SEU_USERNAME/landing-page-financeira.git
git branch -M main
git push -u origin main
```

(Substitua `SEU_USERNAME` pelo seu username do GitHub)

---

## 🎯 Se Pedir Autenticação

GitHub pode pedir para autenticar. Escolha uma opção:

### Opção A: Personal Access Token (Recomendado)
1. Em GitHub, vá em: **Settings → Developer settings → Personal access tokens**
2. Clique em **"Generate new token"**
3. Marca: ✓ repo (acesso completo)
4. Clique em **"Generate token"**
5. **Copia o token** (aparece uma única vez!)
6. Volta no PowerShell e cola como senha

### Opção B: GitHub CLI (Mais Fácil)
1. Instale: https://cli.github.com/
2. Execute no PowerShell:
   ```bash
   gh auth login
   ```
3. Escolha: 
   - GitHub.com
   - HTTPS
   - Sim para usar credencial
4. Pronto!

### Opção C: SSH (Avançado)
Se já tem SSH configurado, use:
```bash
git remote add origin git@github.com:SEU_USERNAME/landing-page-financeira.git
```

---

## ✅ Após Fazer Push

Você vai ver:
```
Enumerating objects: 18, done.
Counting objects: 100% (18/18), done.
Delta compression using up to 8 threads
Compressing objects: 100% (13/13), done.
Writing objects: 100% (18/18), 45.32 KiB | 3.81 MiB/s, done.
Total 18 (delta 0), reused 0 (delta 0), pack-reused 0
remote: Create a pull request for 'main' on GitHub by visiting:
remote:      https://github.com/SEU_USERNAME/landing-page-financeira/pull/new/main

To github.com:SEU_USERNAME/landing-page-financeira.git
 * [new branch]      main -> main
 * Branch 'main' -> origin/main
branch 'main' set to track 'remote' origin/main'.
```

**Parabéns!** 🎉 Seu código está no GitHub!

---

## 🌐 Próximo Passo: Deploy no Railway

1. Acesse: **https://railway.app**
2. Clique em **"Create New Project"**
3. Selecione **"Deploy from GitHub"**
4. Autorize Railway
5. Selecione `landing-page-financeira`
6. Railway detecta Python automaticamente e faz deploy!

---

## 📋 Checklist

- [ ] Criei conta GitHub (se não tinha)
- [ ] Criei repositório `landing-page-financeira`
- [ ] Fiz login no PowerShell (git config)
- [ ] Executei `git remote add origin ...`
- [ ] Executei `git push -u origin main`
- [ ] Código apareceu em GitHub (verifiquei)
- [ ] Pronto para fazer deploy no Railway!

---

## ❓ Erros Comuns

### "repository already exists"
Significa que você já tem um `.git` na pasta. Execute:
```bash
rm -Recurse -Force .git
git init
```

### "Permission denied (publickey)"
Seu SSH não está configurado. Use a Opção A (Personal Access Token) ou B (GitHub CLI).

### "could not read Username"
Use GitHub CLI (`gh auth login`) ou Personal Access Token.

---

**Próximo: Vou te ajudar com Deploy no Railway!** 🚀
