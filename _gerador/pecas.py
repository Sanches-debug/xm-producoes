# Ícones (SVG inline). Peças de xadrez simples, desenhadas para o site.
P = {
 "peao": '<path d="M12 2.5a3.2 3.2 0 0 1 2 5.7c1.3.8 2.1 2.2 2.1 3.8h-1.8l1.1 5H8.6l1.1-5H7.9c0-1.6.8-3 2.1-3.8a3.2 3.2 0 0 1 2-5.7Z"/><rect x="6" y="18" width="12" height="3.5" rx="1"/>',
 "torre": '<path d="M5.5 2.5h3v2.2h2V2.5h3v2.2h2V2.5h3V8l-2.2 2.2V17H7.7v-6.8L5.5 8Z"/><rect x="5" y="18" width="14" height="3.5" rx="1"/>',
 "rei": '<path d="M11 .8h2v2.1h2.1v2H13v2a3.8 3.8 0 0 1 2.6 6.3H8.4A3.8 3.8 0 0 1 11 6.9v-2H8.9v-2H11Z"/><path d="M8.3 14.2h7.4l1 3.8H7.3Z"/><rect x="6" y="18.8" width="12" height="2.9" rx="1"/>',
 "rainha": '<circle cx="4" cy="5.5" r="1.8"/><circle cx="12" cy="3" r="1.8"/><circle cx="20" cy="5.5" r="1.8"/><path d="M4 7.5l3.5 6.5L12 5l4.5 9L20 7.5 18.6 17H5.4Z"/><rect x="5" y="18" width="14" height="3.5" rx="1"/>',
 "cavalo": '<path d="M7 18v-1.8c0-2.6 2.2-3.8 3.4-5.6l-2.6.6c-1.2.3-2.4-.2-2.6-1.3-.2-.9.3-1.5 1-2.1L11 4.2V2l2.2 1.7c3.6.5 5.8 3.6 5.8 7.8V18Z"/><rect x="6" y="18.5" width="13" height="3" rx="1"/>',
 "coroa": '<path d="M2 19V7l5.5 4.5L12 3.5l4.5 8L22 7v12Z"/>',
 "whats": '<path fill-rule="evenodd" d="M12 2.5a9.5 9.5 0 0 0-8.3 14.1L2.4 21.6l5.1-1.3A9.5 9.5 0 1 0 12 2.5Zm0 1.9a7.6 7.6 0 1 1 0 15.2 7.6 7.6 0 0 1 0-15.2Z"/><path transform="translate(6.48 6.48) scale(.46)" d="M20.01 15.38c-1.23 0-2.42-.2-3.53-.56a.977.977 0 0 0-1.01.24l-1.57 1.97c-2.83-1.35-5.48-3.9-6.89-6.83l1.95-1.66c.27-.28.35-.67.24-1.02-.37-1.11-.56-2.3-.56-3.53 0-.54-.45-.99-.99-.99H4.19C3.65 3 3 3.24 3 3.99 3 13.28 10.73 21 20.01 21c.71 0 .99-.63.99-1.18v-3.45c0-.54-.45-.99-.99-.99z"/>',
 "email": '<path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1Zm1 2.4V17h16V7.4l-8 5.4Zm1.6-.4L12 11.3 18.4 7Z" fill-rule="evenodd"/>',
 "local": '<path d="M12 2a7 7 0 0 1 7 7c0 5.2-7 13-7 13S5 14.2 5 9a7 7 0 0 1 7-7Zm0 4a3 3 0 1 0 0 6 3 3 0 0 0 0-6Z" fill-rule="evenodd"/>',
 "rede": '<path d="M12 2a10 10 0 1 1 0 20 10 10 0 0 1 0-20Zm0 2a8 8 0 1 0 0 16 8 8 0 0 0 0-16Zm-1 3h2v4h4v2h-4v4h-2v-4H7v-2h4Z" fill-rule="evenodd"/>',
 "seta": '<path d="M4 11h12.2l-4.6-4.6L13 5l7 7-7 7-1.4-1.4 4.6-4.6H4Z"/>',
}
def icone(nome, cor="currentColor", classe=""):
    c = f' class="{classe}"' if classe else ""
    return f'<svg{c} viewBox="0 0 24 24" fill="{cor}" aria-hidden="true" focusable="false">{P[nome]}</svg>'
