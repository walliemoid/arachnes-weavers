
/*
    ARACHNE'S WEAVERS
    US / UK Crochet Pattern Translator

    Connects translation.html to translator.py w/ flask
*/

document.addEventListener("DOMContentLoaded", () => {

    // Finds HTML elements using existing IDs
    const translateButton = document.getElementById("translate-button");
    const sourceText = document.getElementById("source-text");
    const translatedText = document.getElementById("translated-text");
    const sourceLanguage = document.getElementById("source-language");
    const targetLanguage = document.getElementById("target-language");

    // Checks that all required elements exist, error if not
    if (!translateButton || !sourceText || !translatedText ||
        !sourceLanguage || !targetLanguage) {

        console.error("Translation page elements could not be found.");
        return;
    }

    // Listens for Translate Pattern button to be clicked
    translateButton.addEventListener("click", async () => {

        // Collect the user's inputs
        const pattern = sourceText.value.trim();
        const source = sourceLanguage.value;
        const target = targetLanguage.value;

        // Validates pattern
        if (!pattern) {
            translatedText.value = "Please enter a crochet pattern.";
            return;
        }

        // Makes sure user selects diff translation options
        if (source === target) {
            translatedText.value =
                "Please select two different terminology systems >:/ ";
            return;
        }

        // Display loading message
        translatedText.value = "Translating your pattern...";

        // Prevents users clicking button again while translating
        translateButton.disabled = true;

        try {

            // Sends pattern to server
            const response = await fetch("/translate-pattern", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                // converts information into JSON
                body: JSON.stringify({
                    pattern: pattern,
                    source_system: source.toUpperCase(),
                    target_system: target.toUpperCase()
                })

            });

            // Receives response from Flask
            const data = await response.json();

            // Checks whether Flask returned an error
            if (!response.ok || !data.success) {
                throw new Error(
                    data.error || "Unable to translate the pattern."
                );
            }

            // Displays the translated crochet pattern
            translatedText.value = data.translated_pattern;

        } catch (error) {

            // Display errors if something goes wrong
            console.error("Translation error:", error);

            translatedText.value = "Error: " + error.message;

        } finally {

            // allows the button to work again
            translateButton.disabled = false;

        }

    });

});
