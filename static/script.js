function copyText() {

    let text =
        document.getElementById(
            "translatedText"
        );

    text.select();

    document.execCommand("copy");

    alert("Copied Successfully!");
}