//Encaminhar mensagem para usuario como pou-up
alert("Olá");

//Encaminhar
//Mensagem para usuario com solicitação de confirmação
const retorno = confirm("Você Confirma?");
console.log(retorno);
//Solicitar algo para usuario
const nome = prompt("qual o seu nome?");
console.log(nome);

const numero1 = prompt("escreva um número");
const numero2 = prompt("escreva outro número");

const numero1convertido = Number(numero1);
const numero2convertido = Number(numero2)

const resultado = numero1convertido + numero2convertido
alert(resultado)