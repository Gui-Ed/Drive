//<---- FUNÇÕES DECLARADAS --->

//Criação da Função
function soma (a,b) {
    return a + b
}

function saudacao () {
    console.log("bem-estar")
}

//Utilização da Função
console.log(soma(3,5));
const resultado = soma(10,8);
console.log(resultado);
console.log(soma(2,9));
saudacao()

/*//<--FUNÇÕES ANÔNIMAS-->

const raiz = function(n) {
    return n ** 0.5
}

console.log(raiz(9));

//<--ARROW FUNCTION-->
const raizQuadrada = (n) => n ** 0.5;
console.log(raizQuadrada(9));*/