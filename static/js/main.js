let btn = document.querySelector("button")
let div = document.querySelector("div")

document.addEventListener("DOMContentLoaded", () => {
    btn.addEventListener("click", () => {
        div.style.cssText = "background-color: white; width: 100%; transition: 1s"
    })

})