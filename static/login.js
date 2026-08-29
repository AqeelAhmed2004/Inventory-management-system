const btn = document.getElementById("login_btn");
let login_form = document.getElementById("admin");
const navigational_bar = document.getElementById("navi");
const username = document.getElementById("username");
const password = document.getElementById("password");
const name = "inventorystore";
const pass = "root@123"

btn.addEventListener("click", function(){
    if(username.value===name && password.value === pass ){
           navigational_bar.style.display = "block";
            login_form.style.display = "none";
    }
 
});