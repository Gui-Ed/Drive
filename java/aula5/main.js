// 1.Mostre um alerta com o texto do <h1> ao clicar no botão "Alerta".

function mostrarAlerta(){

const h1 = document.querySelector("#titulo")
const conteudoH1 = h1.textContent

alert(conteudoH1)
}
// 2. Alerta o texto do primero <p> para "Texto alterado" usando JS.

const p = document.querySelector(".texto")
p.innerText = "Texto alterado"


