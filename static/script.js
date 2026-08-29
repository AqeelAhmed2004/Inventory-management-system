const container = document.getElementById("container");

let count = 1;

document.getElementById(`btn1`).addEventListener("click", add);

function add(){
    count++;

    const newDiv = document.createElement("div");
    newDiv.className = "row";
    let options = `<option value="">Select Option</option>`
    products.forEach(product => 
        {options = options + `<option value = ${product[0]}>${product[1]}</option>`});
    newDiv.innerHTML = `
                        <label>Product ${count} :</label>
                        <select name="product_name">
                           ${options}
                        </select>
                        <input type="number" name = "quantity" id = "n${count}" min="1" required>
                        <button type="button" class="btn" id="btn${count}">+</button>
                        `;
    container.appendChild(newDiv);
    document.getElementById(`btn${count}`).addEventListener("click", add);
}


