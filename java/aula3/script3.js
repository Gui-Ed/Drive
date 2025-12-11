//Acessando a tag formulário
const form = document.querySelector(".formulario");
const resultado = document.querySelector(".resultado");

form.addEventListener("submit", function(evento){

    const nome = form.querySelector(".nome").Value
    const sobrenome = form.querySelector(".sobrenome").Value
    const peso = form.querySelector(".peso").Value
    const altura = form.querySelector(".altura").Value

    resultado.innerHTML += `<p>${nome}, ${sobrenome}, ${peso}, ${altura}</ap>`
    form.reset()
})