fetch("http://127.0.0.1:8000/books")
.then(response => response.json())
.then(data => {

    let booksDiv = document.getElementById("books");

    data.forEach(book => {

        booksDiv.innerHTML += `
            <div class="book">
                <h3>${book.title}</h3>
                <p>Genre: ${book.genre}</p>
                <p>Price: ₹${book.price}</p>
            </div>
        `;
    });
});