# cli_qr.py
import typer
from pathlib import Path
from typing import Optional
from qr_utils import build_qr_bytes

app = typer.Typer(help="Gerador de QR Code (PNG) — CLI")

@app.command()
def make(
    url: str = typer.Argument(..., help="URL/conteúdo do QR"),
    out: Path = typer.Option("qr.png", help="Arquivo de saída (PNG)"),
    size: int = typer.Option(10, min=1, help="Tamanho da caixa (box_size)"),
    border: int = typer.Option(4, min=0, help="Borda em módulos"),
    ecc: str = typer.Option("M", help="Correção de erro: L, M, Q, H"),
    fg: str = typer.Option("black", help="Cor dos módulos"),
    bg: str = typer.Option("white", help="Cor de fundo"),
    logo: Optional[Path] = typer.Option(None, help="Caminho do logo opcional"),
    logo_scale: float = typer.Option(0.2, min=0.05, max=0.4, help="Tamanho relativo do logo"),
):
    logo_bytes = None
    if logo and logo.exists():
        logo_bytes = logo.read_bytes()
    data = build_qr_bytes(url, size=size, border=border, ecc=ecc, fg=fg, bg=bg, logo_bytes=logo_bytes, logo_scale=logo_scale)
    out.write_bytes(data)
    typer.echo(f"✅ QR salvo em: {out.resolve()}")

if __name__ == "__main__":
    app()
