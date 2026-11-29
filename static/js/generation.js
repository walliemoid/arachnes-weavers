
/*
    ARACHNE'S WEAVERS
    Crochet Pattern Generation

    Connects generation.html to python crochet circle generator through a Flask server.
*/

// Waits until the HTML page has finished loading.
document.addEventListener("DOMContentLoaded", () => {

    // Finds the HTML elements needed for interaction
    const form = document.getElementById("generation-form");
    const output = document.getElementById("pattern-output");
    const stitchesInput = document.getElementById("starting-stitches");
    const roundsInput = document.getElementById("rounds");

    // checks that all required HTML elements exist.
    if (!form || !output || !stitchesInput || !roundsInput) {
        console.error("ERROR: Generation page elements could not be found :(");
        return;
    }

    // Listens for when the user clicks Generate Pattern button
    form.addEventListener("submit", async (event) => {

        // Prevents page from refreshing when form is submitted.
        event.preventDefault();

        // Collect the user's inputs for sts & rnds
        const stitches = Number(stitchesInput.value);
        const rounds = Number(roundsInput.value);

        // Validates inputs before sending them to Python
        if (!Number.isInteger(stitches) || stitches < 3) {
            output.textContent = "Please enter at least 3 starting stitches.";
            return;
        }

        if (!Number.isInteger(rounds) || rounds < 1) {
            output.textContent = "Please enter at least 1 round.";
            return;
        }

        // Loading message!
        output.textContent = "Generating your crochet pattern...";

        try {

            // Sends user's inputs to Flask server
            const response = await fetch("/generate-pattern", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                // Converts inputs into JSON for Flask
                body: JSON.stringify({
                    stitches: stitches,
                    rounds: rounds
                })

            });

            // Receives response from Flask
            const data = await response.json();

            // Checks whether the server returned an error
            if (!response.ok || !data.success) {
                throw new Error(data.error || "Unable to generate pattern.");
            }

            // Builds pattern for display
            let result = "ARACHNE'S WEAVERS\n";
            result += "YOUR GENERATED CROCHET PATTERN\n\n";

            // Displays each round and total stitch count
            data.pattern.forEach((round) => {

                result += `Round ${round.round}: `;
                result += `${round.instructions} `;
                result += `(${round.total_stitches} stitches)\n`;

            });

            // Displays completed pattern
            output.textContent = result;

        } catch (error) {

            // Display error if something goes wrong.
            console.error("Pattern generation error:", error);

            output.textContent = "Error: " + error.message;

        }

    });

});
