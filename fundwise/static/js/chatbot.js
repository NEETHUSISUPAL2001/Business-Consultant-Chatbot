document.addEventListener("DOMContentLoaded", () => {
    const sendBtn = document.getElementById("sendBtn");
    const userInput = document.getElementById("userInput");
    const chatArea = document.getElementById("chatArea");

    function appendMessage(sender, message) {
        const messageDiv = document.createElement("div");
        messageDiv.classList.add(sender === "user" ? "user-msg" : "bot-msg");
        messageDiv.textContent = message;
        chatArea.appendChild(messageDiv);
        chatArea.scrollTop = chatArea.scrollHeight;
    }

    function appendTypingIndicator() {
        const typingDiv = document.createElement("div");
        typingDiv.classList.add("bot-msg");
        typingDiv.id = "typingIndicator";
        typingDiv.innerHTML = "<i class='fas fa-spinner fa-spin'></i> Bot is typing...";
        chatArea.appendChild(typingDiv);
        chatArea.scrollTop = chatArea.scrollHeight;
    }

    function removeTypingIndicator() {
        const typing = document.getElementById("typingIndicator");
        if (typing) typing.remove();
    }

    async function sendMessage() {
        const message = userInput.value.trim();
        if (!message) return;

        appendMessage("user", message);
        userInput.value = "";
        appendTypingIndicator();

        try {
            const response = await fetch("/chatbot/", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ message }),
            });

            const data = await response.json();
            removeTypingIndicator();
            appendMessage("bot", data.response || "No response from the bot.");
        } catch (err) {
            removeTypingIndicator();
            appendMessage("bot", "An error occurred. Please try again.");
            console.error("Fetch error:", err);
        }
    }

    sendBtn.addEventListener("click", sendMessage);

    userInput.addEventListener("keydown", e => {
        if (e.key === "Enter") sendMessage();
    });
});
