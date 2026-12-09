document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("login-form");
    const email = document.getElementById("email");
    const senha = document.getElementById("senha");
    const botao = document.getElementById("toggle-password");
    if (!form) return;

    // Mostrar / ocultar senha
    botao.addEventListener("click", () => {
        const visivel = senha.type === "text";
        senha.type = visivel ? "password" : "text";
        botao.classList.toggle("is-visible", !visivel);
        botao.setAttribute("aria-label", visivel ? "Mostrar senha" : "Ocultar senha");
    });

    function setErro(input, erroId, mensagem) {
        input.closest(".field").classList.toggle("field--invalid", Boolean(mensagem));
        document.getElementById(erroId).textContent = mensagem;
        return !mensagem;
    }

    form.addEventListener("submit", (event) => {
        const v = email.value.trim();
        let okEmail = true;
        if (!v) okEmail = setErro(email, "email-error", "Informe seu e-mail.");
        else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) okEmail = setErro(email, "email-error", "Digite um e-mail válido.");
        else setErro(email, "email-error", "");

        const okSenha = senha.value
            ? setErro(senha, "senha-error", "")
            : setErro(senha, "senha-error", "Informe sua senha.");

        if (!okEmail || !okSenha) {
            event.preventDefault();
            (okEmail ? senha : email).focus();
        }
    });
});