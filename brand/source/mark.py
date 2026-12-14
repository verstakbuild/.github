# verstak v2 mark: a "v"-shaped dovetail tail sliding out of a socket block. Flat, two layers.
K=10/22
def tail(L=7.5,g=2.5):
    xt=lambda y: 15+g+K*(y+L-24)
    top,bot=6,46-g-L
    return f"{xt(top):.2f},{top} {64-xt(top):.2f},{top} {64-xt(bot):.2f},{bot:.2f} {xt(bot):.2f},{bot:.2f}"
BLOCK="M12 12 H15 L28 48 H36 L49 12 H52 A6 6 0 0 1 58 18 V52 A6 6 0 0 1 52 58 H12 A6 6 0 0 1 6 52 V18 A6 6 0 0 1 12 12 Z"
TAIL="17.20,9 46.80,9 34.59,42.80 29.41,42.80"
def mark(block,tl): return f'<path d="{BLOCK}" fill="{block}"/><polygon points="{TAIL}" fill="{tl}" stroke="{tl}" stroke-width="1.2" stroke-linejoin="round"/>'
F16B="M2.5 5 H4 L7 13 H9 L12 5 H13.5 A1.5 1.5 0 0 1 15 6.5 V13.5 A1.5 1.5 0 0 1 13.5 15 H2.5 A1.5 1.5 0 0 1 1 13.5 V6.5 A1.5 1.5 0 0 1 2.5 5 Z"
F16T="3.4,2 12.6,2 9.3,11.4 6.7,11.4"
def f16(block,tl): return f'<path d="{F16B}" fill="{block}"/><polygon points="{F16T}" fill="{tl}"/>'
def svg(vb,body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{body}</svg>\n'
C=dict(paper="#F4F0E8",graphite="#24211D",ink="#0F0E0C",bone="#E7E1D4",yellow="#F2C230",ochre="#A57605")
W=lambda n,s: open(n,"w").write(s)
W("mark-dark.svg",svg("0 0 64 64",mark(C["bone"],C["yellow"])))
W("mark-light.svg",svg("0 0 64 64",mark(C["graphite"],C["ochre"])))
W("mark-mono.svg",svg("0 0 64 64",mark("#000000","#000000")))
W("mark-mono-white.svg",svg("0 0 64 64",mark("#FFFFFF","#FFFFFF")))
W("fav16-dark.svg",svg("0 0 16 16",f16(C["bone"],C["yellow"])))
W("fav16-light.svg",svg("0 0 16 16",f16(C["graphite"],C["ochre"])))
def tile(bg,block,tl,extra=""):
    return svg("0 0 1024 1024",f'<rect width="1024" height="1024" fill="{bg}"/>{extra}<g transform="translate(512 512) scale(10.2) translate(-32 -32)">{mark(block,tl)}</g>')
W("icon-default.svg",tile(C["graphite"],C["bone"],C["yellow"]))
W("icon-dark.svg",tile(C["ink"],"#BDB6A8",C["yellow"]))
W("icon-clear.svg",tile("#DCD9D3","#FFFFFF","#FFFFFF",'<rect width="1024" height="1024" fill="#FFFFFF" opacity="0.25"/>').replace('fill="#FFFFFF" stroke','fill="#FFFFFF" fill-opacity="0.96" stroke').replace(f'<path d="{BLOCK}" fill="#FFFFFF"/>',f'<path d="{BLOCK}" fill="#FFFFFF" fill-opacity="0.62"/>'))
W("icon-tinted.svg",tile("#141B27","#7F98C4","#DCE6FA"))
W("icon-gray.svg",tile("#2A2A2A","#8F8F8F","#F2F2F2"))
W("layer-block.svg",svg("0 0 64 64",f'<path d="{BLOCK}" fill="{C["bone"]}"/>'))
W("layer-tail.svg",svg("0 0 64 64",f'<polygon points="{TAIL}" fill="{C["yellow"]}" stroke="{C["yellow"]}" stroke-width="1.2" stroke-linejoin="round"/>'))
# android adaptive foreground: 108 canvas, mark fits 66 safe circle (mark bbox ~52 wide -> scale so diag < 66)
W("android-fg.svg",svg("0 0 108 108",f'<rect width="108" height="108" fill="{C["graphite"]}"/><g transform="translate(54 54) scale(0.86) translate(-32 -32)">{mark(C["bone"],C["yellow"])}</g>'))
W("android-mono.svg",svg("0 0 108 108",f'<rect width="108" height="108" fill="#2B3A2F"/><g transform="translate(54 54) scale(0.86) translate(-32 -32)">{mark("#B9E5C3","#B9E5C3")}</g>'))
W("avatar.svg",tile(C["graphite"],C["bone"],C["yellow"]).replace("scale(10.2)","scale(9.0)"))
W("plugin40.svg",svg("0 0 40 40",f'<g transform="translate(20 20) scale(0.56) translate(-32 -32)">{mark(C["graphite"],C["ochre"])}</g>'))
W("plugin40-dark.svg",svg("0 0 40 40",f'<g transform="translate(20 20) scale(0.56) translate(-32 -32)">{mark(C["bone"],C["yellow"])}</g>'))
# repo favicon with dark-mode switch (not uploadable: has <style>)
W("favicon.svg",'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16"><style>.b{fill:#24211D}.t{fill:#A57605}@media (prefers-color-scheme:dark){.b{fill:#E7E1D4}.t{fill:#F2C230}}</style>'+f'<path class="b" d="{F16B}"/><polygon class="t" points="{F16T}"/></svg>\n')
# kerf band: alternating slid tails
band='<rect width="48" height="24" fill="#24211D"/><path d="M0 14 H4 L8 22 H16 L20 14 H28 L32 22 H40 L44 14 H48 V24 H0 Z" fill="#3A3630"/><polygon points="5.5,4 18.5,4 15.2,12 8.8,12" fill="#F2C230"/><polygon points="29.5,6 42.5,6 39.2,14 32.8,14" fill="#E7E1D4"/>'
W("band.svg",svg("0 0 48 24",band))
print("tail",TAIL)
