const fetchProductos = async()=>{
    try{
        const response = await fetch('http://127.0.0.1:8000/productos', {
            mode: "cors",
            headers: {
                "Access-Control-Allow-Origin": "*"
            }
        }
    );
        console.log(response)
        const jsondata = await response.json();
        const productos_lista = document.getElementById("productos")
        for (let index = 0; index < jsondata.length; index++) {
            productos_lista.innerHTML += `<li>${jsondata[index]["nombre"]}</li>`
        }
    }catch(error){
        console.log("Error Fetching data ",error);
    }
   
}

fetchProductos()