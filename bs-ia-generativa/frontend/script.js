const messagesDiv = document.getElementById('messages');
const input = document.getElementById('input');

function addMessage(text, sender) {
  const div = document.createElement('div');
  div.className = `message ${sender}`;
  div.innerText = text;
  messagesDiv.appendChild(div);
  messagesDiv.scrollTop = messagesDiv.scrollHeight;
  return div;
}

async function sendMessage() {
  const text = input.value.trim();
  if (!text) return;

  addMessage(text, 'user');
  input.value = '';
  console.log('teste');
  const botDiv = addMessage('Digitando...', 'bot');

  try {
    const response = await fetch('/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: text })
      
      
      
    });

    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    botDiv.innerText = '';

    while (true) {
      const { value, done } = await reader.read();
      if (done) break;

      const chunk = decoder.decode(value);

      if (chunk.includes('[digitando]')) continue;

      botDiv.innerText += chunk;
      messagesDiv.scrollTop = messagesDiv.scrollHeight;
    }

  } catch (error) {
    botDiv.innerText = 'Erro ao conectar com o servidor.';
  }
}

input.addEventListener('keydown', (e) => {
  if (e.key === 'Enter') sendMessage();
});