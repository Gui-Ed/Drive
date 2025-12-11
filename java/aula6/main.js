// crie um objeto catalogo com a propriedade 
// "livros" e 3 objetos com as propriedades
// "titulo", "autor", "ano"(Number), "disponivel"(booleano)

/*const catalogo = {
    "livros": [
        {
            "titulo": "O Morro dos Ventos Uivantes",
            "autor": "Emily Bront",
            "ano": 1847,
            "disponivel": true
        },
        {
            "titulo": "O Tempo e o Vento",
            "autor": "Érico Veríssimo",
            "ano": 1950,
            "disponivel": false
        },
        {
            "titulo": "",
            "autor": "",
            "ano": 1,
            "disponivel": true
        },
    ]
}*/

//Método para fazer requisições
fetch("https://pokeapi.co/api/v2/pokemon/121")
.then(Response => {
    return Response.json()
})
.then(data => {
    console.log(data.nome)
})
