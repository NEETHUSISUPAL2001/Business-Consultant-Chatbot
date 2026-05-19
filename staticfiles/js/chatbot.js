async function sendMessage() {
    const input = document.getElementById('user-input');
    const message = input.value.trim();
    if (!message) return;

    const chat = document.getElementById('chat-box');
    chat.innerHTML += `<div><b>You:</b> ${message}</div>`;
    input.value = '';

    const response = await fetch('/chat/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': getCSRFToken()
        },
        body: JSON.stringify({message})
    });

    const data = await response.json();
    chat.innerHTML += `<div><b>Bot:</b> ${data.response}</div>`;
    chat.scrollTop = chat.scrollHeight;
}

function getCSRFToken() {
    return document.cookie
        .split('; ')
        .find(row => row.startsWith('csrftoken='))
        ?.split('=')[1];
}
