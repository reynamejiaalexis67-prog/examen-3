function saludar(){

// let es una palabra reservada para declarar variables que cambiaran
// const es una palabra serservada para valores constantes 
// vardeclarar variales pero en versiones nuevas de js 


const humano = document.getElementById("texto-nombre").value
alert("Hello word"+ humano);



// asi se ponen comentario de una linea 



/*
asi se crean comentarios entre lienas 
*/
}

function sumar(){
 let numero1= parseInt(document.getElementById("valor1").value);
 let numero2= parseInt(document.getElementById("valor2").value);

 let suma = numero1 + numero2;

 alert ("la suma es " + suma )

}

function comparar (){
let digito1= parseInt(document.getElementById("numero1").value)
let  digito2= parseInt(document.getElementById("numero2").value)

if (digito1 > digito2)
{
    alert("el digito mayor es " + digito1)
}

else 
{
        alert("el digito mayor es" + digito2)
}




}