function searchMovies(){
    let input = document.getElementById("search").value.toLowerCase();
    let cards = document.getElementsByClassName("movie-card");

    for(let i=0;i<cards.length;i++){
        let text = cards[i].innerText.toLowerCase();

        if(text.includes(input)){
            cards[i].style.display = "block";
        }else{
            cards[i].style.display = "none";
        }
    }
}
