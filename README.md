# 🖥️ Hello World KDE

> Aplicativo Hello World para **KDE Neon / Ubuntu**  
> Feito com **Python 3 + PyQt5** · Tema **Catppuccin Mocha**

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![PyQt5](https://img.shields.io/badge/PyQt5-5.x-green?logo=qt&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-cba6f7)
![Platform](https://img.shields.io/badge/platform-KDE%20Neon%20%7C%20Ubuntu-orange)
![Status](https://img.shields.io/badge/status-stable-a6e3a1)

---

## ✨ Sobre

Aplicativo simples que exibe **Hello, World!** em uma janela nativa do KDE.  
Ideal para quem está começando a desenvolver aplicativos para Linux com Python e PyQt5.

---

## 📦 Instalação

### ✅ Opção 1 — Pacote `.deb` (recomendado)

Baixe o `.deb` na aba [Releases](../../releases), dê **dois cliques** e instale pelo Discover.

Ou pelo terminal:

```bash
sudo dpkg -i hello-world-kde_1.0.deb
sudo apt install -f
```

### 🐍 Opção 2 — Rodar pelo código fonte

```bash
git clone https://github.com/seu-usuario/hello-world-kde.git
cd hello-world-kde
sudo apt install python3-pyqt5
python3 src/hello_world.py
```

---

## 🏗️ Build do pacote `.deb`

```bash
chmod +x build.sh
./build.sh
# Gera: hello-world-kde_1.0.deb
```

---

## 📁 Estrutura do projeto

```
hello-world-kde/
├── src/
│   └── hello_world.py              # Código principal
├── assets/
│   └── hello-world-kde.svg         # Ícone do app
├── debian/
│   ├── control                     # Metadados do pacote
│   ├── hello-world-kde.desktop     # Atalho no menu KDE
│   └── postinst                    # Script pós-instalação
├── .github/
│   └── workflows/
│       └── build.yml               # GitHub Actions — gera .deb automático
├── build.sh                        # Script para gerar o .deb
├── LICENSE
└── README.md
```

---

## 🛠️ Requisitos

| Requisito | Versão |
|---|---|
| Python | 3.8+ |
| PyQt5 | 5.x |
| Sistema | KDE Neon, Ubuntu 20.04+ ou qualquer distro com Qt5 |

---

## 🤝 Contribuindo

1. Faça um **fork** do projeto
2. Crie uma branch: `git checkout -b minha-feature`
3. Commit: `git commit -m 'feat: minha feature'`
4. Push: `git push origin minha-feature`
5. Abra um **Pull Request**

---

## 📄 Licença

MIT © [seu-usuario](https://github.com/seu-usuario)
