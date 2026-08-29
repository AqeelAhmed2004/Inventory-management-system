const btn_product = document.getElementById("product_hide_p");
let product_table = document.getElementById("product_table_product");
const product_btn_section = document.getElementById("product_hide");

btn_product.addEventListener("click", function(){
    product_table.style.display = "block";
    product_btn_section.style.display = "none";
})

const btn_khata = document.getElementById("khata_hide_k");
let khata_table = document.getElementById("product_table_khata");
const khata_btn_section = document.getElementById("khata_hide");

btn_khata.addEventListener("click", function(){
    khata_table.style.display = "block";
    khata_btn_section.style.display = "none";
});