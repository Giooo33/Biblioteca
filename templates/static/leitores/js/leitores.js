function add_livro(){

    bookcase = document.getElementById("form-livro")

    html = "<br> <div class='row'> <div class='col-md'> <input type='text' placeholder='livro' class='form-control' name='livro'> </div> <div class='col-md'> <input type='text' placeholder='autor' class='form-control' name='autor'> </div> <div class='col-md'> <input type='number' placeholder='ano' class='form-control' name='ano'> </div> </div>"


    bookcase.innerHTML += html


}