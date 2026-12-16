let flipped = false
let buffer = []
const flasscard_text = document.getElementById('flasscard-text')

let flasscards

document.addEventListener("DOMContentLoaded", () => {
    flasscards = JSON.parse(document.getElementById("flasscards-json").textContent)
    Shuffle(flasscards)
    while ((buffer.length < 6) && (flasscards.length > 0)) {
        buffer.push(flasscards.pop())
    }
    const currcard = buffer[0]
    flasscard_text.innerText = currcard.native_text
})

function FlipFlasscard() {
    if (buffer) {
        const currcard = buffer[0]
        flasscard_text.innerText = currcard.native_text
        if (flipped) {
            flasscard_text.innerText = currcard.native_text
        }
        else {
            flasscard_text.innerText = currcard.foreign_text
        }
        flipped = !flipped
    }
}

function ReportStatus(know) {
    const currflasscard = buffer.shift()
    if (know) {
        if (flasscards.length > 0) {
            buffer.push(flasscards.pop())
        }
    }
    else {
        buffer.push(currflasscard)
    }
    if (buffer.length > 0) {
        flasscard_text.innerText = buffer[0].native_text
        flipped = false
    }
    else {
        const home_url = new URL('/', window.location.origin)
        window.location.href = home_url.toString()
    }
    
}

function Shuffle(array) {
    for (i = array.length - 1; i > 0; i--) {
        let rnd = Math.floor(Math.random() * i);
        [array[i], array[rnd]] = [array[rnd], array[i]]
    }
}