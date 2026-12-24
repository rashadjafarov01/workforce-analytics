from pathlib import Path
import numpy as np

def report(folder, labels, values, unit, finding):
    """Write a compact, zero-based, signed comparison chart."""
    from html import escape
    assert len(values) == len(labels) and np.isfinite(values).all()
    left, right = min(0, min(values)), max(0, max(values))
    scale = 475 / (right - left or 1)
    origin = 205 - left * scale
    height = 84 + 41 * len(values)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 {height}" width="840" height="{height}">',
           f'<rect width="840" height="{height}" rx="16" fill="#101f32"/>',
           '<g font-family="Arial,sans-serif" fill="#e7f1fa" font-size="16">',
           f'<text x="24" y="34" fill="#76e4d0" font-weight="bold">{escape(unit)}</text>']
    for i, (label, v) in enumerate(zip(labels, values)):
        y = 58 + i * 41
        color = '#ff967f' if v < 0 else '#52ccba'
        svg += [f'<text x="24" y="{y+16}">{escape(str(label))}</text>',
                f'<rect x="{origin+min(0,v)*scale:.2f}" y="{y}" width="{abs(v)*scale:.2f}" height="20" rx="4" fill="{color}"/>',
                f'<text x="812" y="{y+16}" text-anchor="end">{v:,.2f}</text>']
    (folder / 'result.svg').write_text('\n'.join(svg + ['</g></svg>']))
    (folder / 'finding.txt').write_text(finding + '\n')
    print(folder.name, finding)


