# main.py (FastAPI)
from fastapi import FastAPI, Query, File, UploadFile, Form, HTTPException
from fastapi.responses import Response
from qr_utils import build_qr_bytes
import qrcode
from qrcode.image.svg import SvgImage
from io import BytesIO

app = FastAPI(title="QR Generator API", version="1.0.0")

@app.get("/qr", summary="Gera QR PNG (via query string)")
def qr_png(
    url: str = Query(..., description="URL/conteúdo do QR"),
    size: int = Query(10, ge=1),
    border: int = Query(4, ge=0),
    ecc: str = Query("M", regex="^[LMQH]$", description="Nível de correção: L/M/Q/H"),
    fg: str = Query("black"),
    bg: str = Query("white"),
):
    img_bytes = build_qr_bytes(url, size=size, border=border, ecc=ecc, fg=fg, bg=bg)
    return Response(content=img_bytes, media_type="image/png")

@app.post("/qr", summary="Gera QR PNG (multipart com logo opcional)")
async def qr_png_post(
    url: str = Form(...),
    size: int = Form(10),
    border: int = Form(4),
    ecc: str = Form("M"),
    fg: str = Form("black"),
    bg: str = Form("white"),
    logo: UploadFile | None = File(None),
    logo_scale: float = Form(0.2),
):
    logo_bytes = await logo.read() if logo else None
    try:
        img_bytes = build_qr_bytes(url, size=size, border=border, ecc=ecc, fg=fg, bg=bg, logo_bytes=logo_bytes, logo_scale=logo_scale)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    return Response(content=img_bytes, media_type="image/png")

@app.get("/qr.svg", summary="Gera QR SVG")
def qr_svg(
    url: str = Query(...),
    border: int = Query(4, ge=0),
    ecc: str = Query("M", regex="^[LMQH]$"),
    fg: str = Query("#000"),
    bg: str = Query("#fff"),
    scale: int = Query(4, ge=1, description="Escala do SVG em px por módulo"),
):
    qr = qrcode.QRCode(error_correction={"L": qrcode.constants.ERROR_CORRECT_L, "M": qrcode.constants.ERROR_CORRECT_M, "Q": qrcode.constants.ERROR_CORRECT_Q, "H": qrcode.constants.ERROR_CORRECT_H}[ecc], border=border, box_size=scale, image_factory=SvgImage)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fg, back_color=bg)
    buff = BytesIO()
    img.save(buff)
    return Response(content=buff.getvalue(), media_type="image/svg+xml")
