# qr_utils.py
from io import BytesIO
from typing import Optional
import qrcode
from qrcode.constants import ERROR_CORRECT_L, ERROR_CORRECT_M, ERROR_CORRECT_Q, ERROR_CORRECT_H
from PIL import Image, ImageDraw

_ECC = {
    "L": ERROR_CORRECT_L,
    "M": ERROR_CORRECT_M,
    "Q": ERROR_CORRECT_Q,
    "H": ERROR_CORRECT_H,
}

def build_qr_bytes(
    url: str,
    size: int = 10,
    border: int = 4,
    ecc: str = "M",
    fg: str = "black",
    bg: str = "white",
    logo_bytes: Optional[bytes] = None,
    logo_scale: float = 0.2,
) -> bytes:
    """
    Gera um QR Code em PNG (bytes).
    - url: conteúdo do QR (link).
    - size: tamanho de cada "quadradinho" (box_size).
    - border: borda em módulos.
    - ecc: nível de correção de erro (L, M, Q, H).
    - fg/bg: cores (CSS-like: 'black', '#000', 'rgb(0,0,0)').
    - logo_bytes: bytes de imagem opcional para sobrepor no centro.
    - logo_scale: fração do lado menor do QR para dimensionar o logo.
    """
    ecc = ecc.upper()
    if ecc not in _ECC:
        raise ValueError("ecc deve ser um de: L, M, Q, H")

    qr = qrcode.QRCode(
        version=None,
        error_correction=_ECC[ecc],
        box_size=size,
        border=border,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fg, back_color=bg).convert("RGBA")

    if logo_bytes:
        logo = Image.open(BytesIO(logo_bytes)).convert("RGBA")
        # redimensiona logo
        min_side = min(img.size)
        target = int(min_side * logo_scale)
        logo.thumbnail((target, target), Image.LANCZOS)

        # cria "fundo" branco arredondado sob o logo para contraste
        pad = max(6, target // 12)
        box_size = (logo.size[0] + 2*pad, logo.size[1] + 2*pad)
        bg_circle = Image.new("RGBA", box_size, (255, 255, 255, 0))
        draw = ImageDraw.Draw(bg_circle)
        radius = box_size[0]//2 if abs(box_size[0]-box_size[1]) < 3 else min(box_size)//2
        # desenha um retângulo arredondado (fallback caso não seja perfeito círculo)
        draw.rounded_rectangle([0,0,box_size[0],box_size[1]], radius=radius, fill=(255,255,255,230))

        # compõe no centro
        x = (img.size[0] - box_size[0]) // 2
        y = (img.size[1] - box_size[1]) // 2
        img.alpha_composite(bg_circle, (x, y))

        x_logo = x + pad
        y_logo = y + pad
        img.alpha_composite(logo, (x_logo, y_logo))

    buff = BytesIO()
    img.save(buff, format="PNG")
    return buff.getvalue()
