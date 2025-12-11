const nome = prompt("digite seu nome completo: ");

document.body.innerHTML += `<strong>Seu nome é: </strong>${nome}`;
document.body.innerHTML += `<h1> O nome tem ${nome.length} letras</h1>`;
document.body.innerHTML += `<h1> Segunda letra do seu nome é: ${nome[1]}</h1>`;
document.body.innerHTML += `<h1> O índice da primeira ocorrência da letra: ${nome.indexOf("l")}</h1>`;
document.body.innerHTML += `<h1> O índice da última ocorrência da letra: ${nome.lastIndexOf("l")}</h1>`;
document.body.innerHTML += `<h1> As últimas 3 letras do nome: ${nome.slice(-3)}</h1>`;
document.body.innerHTML += `<h1> As palavras do nome: ${nome.split("")}`;
document.body.innerHTML += `<h1> Seu nome todo em maiúsculas: ${nome.toLocaleUpperCase()}</h1>`; 
document.body.innerHTML += `<h1> O nome todo em minúsculas: ${nome.toLocaleLowerCase()}</h1>`;