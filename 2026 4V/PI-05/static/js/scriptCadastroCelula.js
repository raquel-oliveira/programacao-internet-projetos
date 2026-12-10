let divNome=document.getElementById("divNome");
let divCelula=document.getElementById("divCelula")
let selectCelula = document.getElementById("celula");
let inputNome = document.getElementById("nome");


function setRequired(el, req) {
    if (req) {
        el.setAttribute("required", "");
    } else {
        el.removeAttribute("required");
    }
}


function checkMarcar() {
    if (document.getElementById("novaCelula").checked) {
        divCelula.style.display="none";
        divNome.style.display="block";
        setRequired(selectCelula, false);
        setRequired(inputNome, true);
    } else {
        divCelula.style.display="block";
        divNome.style.display="none";
        setRequired(selectCelula, true);
        setRequired(inputNome, false);
    }
}


divCelula.style.display="block";
divNome.style.display="none";
setRequired(selectCelula, true);
setRequired(inputNome, false);