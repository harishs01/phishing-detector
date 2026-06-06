document.addEventListener("DOMContentLoaded", () => {

    const textarea = document.querySelector("textarea");

    if(textarea){

        textarea.addEventListener("input", () => {

            let count = textarea.value.length;

            console.log(
                "Characters:",
                count
            );

        });

    }

});