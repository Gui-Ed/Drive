/*//Criação de Objeto
const pessoa = {
    nome: "La",
    sobrenome: "Bubu",
    idade: 50
};

//Acessando atributo
console.log(pessoa.nome);
console.log(pessoa.sobrenome);
console.log(pessoa.idade);

//FUNÇÃO FÁBRICA
function criarPessoas(nome, sobrenome, idade) {
    return {
        nome,
        sobrenome,
        idade
    };
}

const pessoa2 = criarPessoas("La", "Bubu", 10);
const pessoa3 = criarPessoas("Le", "Bubu", 15);
console.log(pessoa2.nome);
console.log(pessoa3.idade);
*/

function criarCachorro (nome, idade) {
    return {
        nome,
        idade,

        aniversario() {
            this.idade += 1
        }
    };
}

const cachorro1 = criarCachorro("Bob", 7);
console.log(cachorro1.idade);
cachorro1.aniversario();
console.log(cachorro1.idade);
