function searchEvents() {

    let input =
        document.getElementById("searchInput")
        .value.toLowerCase();

    let cards =
        document.querySelectorAll(".card");

    cards.forEach(card => {

        let title =
            card.querySelector("h2")
            .innerText
            .toLowerCase();

        if (title.includes(input)) {
            card.style.display = "block";
        } else {
            card.style.display = "none";
        }

    });

}

function filterEvents() {

    let category =
        document.getElementById("categoryFilter")
        .value;

    let cards =
        document.querySelectorAll(".card");

    cards.forEach(card => {

        let eventCategory =
            card.dataset.category;

        if (category === "all" ||
            eventCategory === category) {
            card.style.display = "block";
        } else {
            card.style.display = "none";
        }

    });

}