function copyText(text){if(navigator.clipboard){navigator.clipboard.writeText(text).then(()=>alert('Código copiado!'));}else{const t=document.createElement('textarea');t.value=text;document.body.appendChild(t);t.select();document.execCommand('copy');t.remove();alert('Código copiado!')}}

function toggleMenu(){document.body.classList.toggle('menu-open')}
