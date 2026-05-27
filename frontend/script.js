async function downloadVideo() {

    const url = document.getElementById("url").value;

    const message = document.getElementById("message");

    if (url === "") {
        message.innerText = "❌ Please enter YouTube URL";
        return;
    }

    message.innerText = "⏳ Downloading Video...";

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/download",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    url: url
                })
            }
        );

        const data = await response.json();

        if (data.success) {

            // Success Message
            message.innerText = "✅ Your Video is Downloaded";

            // Auto Refresh After 2 Seconds
            setTimeout(() => {
                location.reload();
            }, 2000);

        } else {

            message.innerText = "❌ " + data.message;
        }

    }
    catch (error) {

        message.innerText = "❌ Server Error";
    }
}