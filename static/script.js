const container = document.getElementById("container")

let count = 1;

document.getElementById(`btn1`).addEventListener("click", add);

function add(){
    count++;

    const newDiv = document.createElement("div");
    newDiv.className = "row";

    newDiv.innerHTML = `
                        <label>Product ${count} :</label>
                        <input type = "text" id="p${count}" placeholder="Enter Product">
                        <input type="number" id = "n${count}">
                        <button type="button" id="btn${count}">+</button>
                        `;
    container.appendChild(newDiv);
    document.getElementById(`btn${count}`).addEventListener("click", add);
}