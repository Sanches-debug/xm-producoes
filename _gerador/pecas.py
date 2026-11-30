# Ícones (SVG inline). Peças de xadrez simples, desenhadas para o site.
P = {
 "peao": '<path d="M12 2.5a3.2 3.2 0 0 1 2 5.7c1.3.8 2.1 2.2 2.1 3.8h-1.8l1.1 5H8.6l1.1-5H7.9c0-1.6.8-3 2.1-3.8a3.2 3.2 0 0 1 2-5.7Z"/><rect x="6" y="18" width="12" height="3.5" rx="1"/>',
 "torre": '<path d="M5.5 2.5h3v2.2h2V2.5h3v2.2h2V2.5h3V8l-2.2 2.2V17H7.7v-6.8L5.5 8Z"/><rect x="5" y="18" width="14" height="3.5" rx="1"/>',
 "rei": '<path d="M11 .8h2v2.1h2.1v2H13v2a3.8 3.8 0 0 1 2.6 6.3H8.4A3.8 3.8 0 0 1 11 6.9v-2H8.9v-2H11Z"/><path d="M8.3 14.2h7.4l1 3.8H7.3Z"/><rect x="6" y="18.8" width="12" height="2.9" rx="1"/>',
 "rainha": '<circle cx="4" cy="5.5" r="1.8"/><circle cx="12" cy="3" r="1.8"/><circle cx="20" cy="5.5" r="1.8"/><path d="M4 7.5l3.5 6.5L12 5l4.5 9L20 7.5 18.6 17H5.4Z"/><rect x="5" y="18" width="14" height="3.5" rx="1"/>',
 "cavalo": '<path d="M7 18v-1.8c0-2.6 2.2-3.8 3.4-5.6l-2.6.6c-1.2.3-2.4-.2-2.6-1.3-.2-.9.3-1.5 1-2.1L11 4.2V2l2.2 1.7c3.6.5 5.8 3.6 5.8 7.8V18Z"/><rect x="6" y="18.5" width="13" height="3" rx="1"/>',
 "coroa": '<path d="M2 19V7l5.5 4.5L12 3.5l4.5 8L22 7v12Z"/>',
 "whats": '<path d="M12 2.2A9.8 9.8 0 0 0 3.6 17l-1.4 4.8 5-1.3A9.8 9.8 0 1 0 12 2.2Zm0 2a7.8 7.8 0 1 1-4 14.5l-.4-.2-2.6.7.7-2.5-.3-.4A7.8 7.8 0 0 1 12 4.2Zm-3.3 3.5c-.3 0-.7.1-1 .5-.4.4-1.3 1.3-1.3 3.1s1.3 3.6 1.5 3.8c.2.3 2.6 4 6.3 5.4 3 1.2 3.7 1 4.3.9.7-.1 2.1-.9 2.4-1.7.3-.8.3-1.6.2-1.7l-.7-.4-2.3-1.1c-.3-.1-.5-.2-.8.2l-1 1.3c-.2.2-.4.2-.7.1a8 8 0 0 1-4-3.5c-.3-.5.3-.5.9-1.6.1-.2 0-.4 0-.5l-1.1-2.6c-.3-.7-.6-.6-.8-.6Z"/>',
 "email": '<path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1Zm1 2.4V17h16V7.4l-8 5.4Zm1.6-.4L12 11.3 18.4 7Z" fill-rule="evenodd"/>',
 "local": '<path d="M12 2a7 7 0 0 1 7 7c0 5.2-7 13-7 13S5 14.2 5 9a7 7 0 0 1 7-7Zm0 4a3 3 0 1 0 0 6 3 3 0 0 0 0-6Z" fill-rule="evenodd"/>',
 "rede": '<path d="M12 2a10 10 0 1 1 0 20 10 10 0 0 1 0-20Zm0 2a8 8 0 1 0 0 16 8 8 0 0 0 0-16Zm-1 3h2v4h4v2h-4v4h-2v-4H7v-2h4Z" fill-rule="evenodd"/>',
 "seta": '<path d="M4 11h12.2l-4.6-4.6L13 5l7 7-7 7-1.4-1.4 4.6-4.6H4Z"/>',
}
def icone(nome, cor="currentColor", classe=""):
    c = f' class="{classe}"' if classe else ""
    return f'<svg{c} viewBox="0 0 24 24" fill="{cor}" aria-hidden="true" focusable="false">{P[nome]}</svg>'
