const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
recognition.lang = "en-IN";

const chatArea = document.getElementById("chatArea");
const textInput = document.getElementById("textInput");

function addMessage(text, cls) {
  const div = document.createElement("div");
  div.className = `msg ${cls}`;
  div.innerHTML = text;
  chatArea.appendChild(div);
  chatArea.scrollTop = chatArea.scrollHeight;
}

function typeText(element, text, i = 0) {
  if (i < text.length) {
    element.innerHTML += text.charAt(i);
    setTimeout(() => typeText(element, text, i + 1), 20);
  }
}

async function askAI(text) {
  addMessage(`<span class="user">You:</span> ${text}`, "user");

  const res = await fetch("http://127.0.0.1:8000/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message: text })
  });

  const data = await res.json();

  const wrapper = document.createElement("div");
  wrapper.className = "msg bot";

  chatArea.appendChild(wrapper);

  typeText(wrapper, data.reply.replace(/<br><br>/g, "\n\n"));

  speak(stripHtml(data.reply));
}

function speak(text) {
  speechSynthesis.cancel();
  const s = new SpeechSynthesisUtterance(text);
  s.lang = "en-IN";
  speechSynthesis.speak(s);
}

function startListening() {
  recognition.start();
  document.getElementById("status").innerText = "Listening…";
}

recognition.onresult = (e) => {
  askAI(e.results[0][0].transcript);
};

function stopAll() {
  recognition.stop();
  speechSynthesis.cancel();
  document.getElementById("status").innerText = "Stopped";
}

function stripHtml(html) {
  const d = document.createElement("div");
  d.innerHTML = html;
  return d.textContent;
}

textInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && textInput.value) {
    askAI(textInput.value);
    textInput.value = "";
  }
});
