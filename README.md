# 🔗 QR Code Generator — Python (CLI + API + UI)

Um **gerador de QR Code** simples e completo, pronto para uso de três formas:
- **CLI (linha de comando)** — ideal para uso rápido e automações locais;
- **API (FastAPI)** — integre a geração de QR aos seus sistemas;
- **UI (Streamlit)** — interface visual para colar o link, ajustar opções e baixar o PNG.

> Saídas: **PNG** (raster) e **SVG** (vetorial). Suporte a **logo central** e níveis de correção de erro (ECC).

---

## ✨ Funcionalidades
- Geração de QR a partir de **URL ou qualquer texto**;
- **ECC** configurável: `L`, `M`, `Q`, `H` (maior = mais tolerante a falhas/obstruções);
- **Cores** personalizadas (módulos e fundo);
- **Logo central opcional** com escala relativa;
- **PNG** (CLI, API e UI) e **SVG** (endpoint `/qr.svg`);
- Projeto único com **código compartilhado** entre CLI, API e UI.

---

## 🧰 Stack
- **Python 3.10+**
- [qrcode](https://pypi.org/project/qrcode/) + [Pillow](https://pypi.org/project/Pillow/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [Streamlit](https://streamlit.io/)
- [Typer](https://typer.tiangolo.com/)

---

## 🗂️ Estrutura do projeto
```
qr_generator_py/
├─ app.py            # UI Streamlit
├─ cli_qr.py         # CLI (Typer)
├─ main.py           # API (FastAPI)
├─ qr_utils.py       # Funções compartilhadas de geração
├─ requirements.txt  # Dependências
└─ README.md
```

---

## 🚀 Instalação
```bash
cd qr_generator_py
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
```

---

## 🏃‍♂️ Uso rápido

### 1) CLI (linha de comando)
Gera um **PNG** local a partir de uma URL/texto.

```bash
python cli_qr.py make "https://exemplo.com"   --out qr.png   --ecc H   --size 10   --border 4   --fg "#000000"   --bg "#ffffff"   --logo ./logo.png   --logo-scale 0.2
```

**Parâmetros principais (CLI):**

| Parâmetro     | Tipo    | Padrão   | Descrição |
|---            |---      |---       |---        |
| `url`         | arg     | —        | Conteúdo do QR (link/texto). |
| `--out`       | caminho | `qr.png` | Caminho de saída (PNG). |
| `--ecc`       | str     | `M`      | Correção de erro: `L`, `M`, `Q`, `H`. |
| `--size`      | int     | `10`     | Tamanho do módulo (box_size). |
| `--border`    | int     | `4`      | Borda (módulos). Recomendado ≥ 4. |
| `--fg`        | str     | `black`  | Cor dos módulos. |
| `--bg`        | str     | `white`  | Cor de fundo. |
| `--logo`      | caminho | —        | Logo opcional (PNG/JPG). |
| `--logo-scale`| float   | `0.2`    | Fração do lado menor do QR (0.05–0.4). |

> Dica: use `--ecc H` se for inserir logo maior ou imprimir com baixa qualidade.

---

### 2) API (FastAPI)
Suba o servidor:
```bash
uvicorn main:app --reload --port 8000
```

- **Docs interativas (Swagger):** `http://127.0.0.1:8000/docs`

**Endpoints:**

| Método | Rota      | Descrição           | Saída |
|---     |---        |---                  |---    |
| GET    | `/qr`     | Gera QR **PNG** via query string | `image/png` |
| POST   | `/qr`     | Gera QR **PNG** com **logo** (multipart) | `image/png` |
| GET    | `/qr.svg` | Gera QR **SVG** (vetorial) | `image/svg+xml` |

**Exemplos de uso (cURL):**
```bash
# PNG via GET
curl "http://127.0.0.1:8000/qr?url=https://exemplo.com&ecc=H&fg=%23000&bg=%23fff&size=10&border=4" -o qr.png

# PNG via POST (com logo)
curl -X POST "http://127.0.0.1:8000/qr"   -F "url=https://exemplo.com"   -F "ecc=Q" -F "size=10" -F "border=4"   -F "fg=#000" -F "bg=#fff"   -F "logo=@./logo.png" -F "logo_scale=0.2"   -o qr.png

# SVG vetorial (ideal p/ impressão)
curl "http://127.0.0.1:8000/qr.svg?url=https://exemplo.com&ecc=M&fg=%23000&bg=%23fff&border=4&scale=6" -o qr.svg
```

**Query/Body (principais):**
- `url` (str) — conteúdo do QR;
- `size` (int, padrão 10);
- `border` (int, padrão 4);
- `ecc` (str: `L|M|Q|H`, padrão `M`);
- `fg` / `bg` (str: hex, nome CSS);
- `logo` (arquivo, opcional no POST);
- `logo_scale` (float: 0.05–0.4, padrão 0.2).

---

### 3) UI (Streamlit)
Interface visual com **prévia** e **download** do PNG.
```bash
streamlit run app.py
```
- Informe a URL, escolha ECC/cores/borda/tamanho e (opcional) suba um logo.
- Clique em **Gerar QR** para visualizar e baixar.

---

## 🧪 Boas práticas de leitura
- **Contraste:** módulos escuros sobre fundo claro funcionam melhor;
- **Borda (quiet zone):** mantenha `border ≥ 4` para leitores interpretarem corretamente;
- **ECC:** use `H` se houver **logo central** ou se o QR for impresso pequeno;
- **Tamanho:** para impressão, prefira **SVG** e dimensione conforme a distância de leitura.

---

## 🗺️ Roadmap (ideias)
- Tipos prontos: **Wi‑Fi**, **vCard**, **WhatsApp**, **Pix**;
- Geração em **lote** a partir de CSV;
- Página web estática consumindo a API;
- Storage/Histórico e contador de geração.

---

## 🙌 Créditos
- Baseado em `qrcode` (geração) e `Pillow` (imagem).
- API com **FastAPI**, CLI com **Typer** e UI com **Streamlit**.
