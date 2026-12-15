"""Create an A4 PDF from the 300-DPI portfolio PNG."""
from pathlib import Path
from PIL import Image
exports = Path(__file__).parent / 'exports'
with Image.open(exports / 'portfolio_a4.png') as source:
    assert source.size == (2480, 3508), 'Expected A4 at 300 DPI'
    source.convert('RGB').save(exports / 'portfolio_a4.pdf', 'PDF', resolution=300.0)
