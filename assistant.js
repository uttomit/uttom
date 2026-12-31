// Page assistant: chat help and message form, bottom-right corner
(function () {
  const root = new URL(".", document.currentScript.src).href; // website folder
  const EMAIL = "uttomite@gmail.com";

  const style = document.createElement("style");
  style.textContent = `
    #ua-btn, #ua-box { position: fixed; right: 16px; z-index: 50; font: 14px system-ui, sans-serif; }
    #ua-btn { bottom: 16px; padding: 12px 18px; border: 1px solid #fff; border-radius: 30px; background: #504562; color: #fff; font-weight: 700; cursor: pointer; }
    #ua-box { bottom: 72px; width: min(320px, calc(100vw - 32px)); max-height: calc(100vh - 90px); overflow-y: auto; padding: 12px; background: #121212; color: #fff; border: 1px solid #fff; border-radius: 14px; text-align: left; }
    #ua-box[hidden] { display: none; }
    #ua-log { display: flex; flex-direction: column; gap: 6px; max-height: 200px; overflow-y: auto; margin: 8px 0; }
    #ua-log div { padding: 7px 10px; border-radius: 10px; background: #2e2e2e; align-self: flex-start; }
    #ua-log div.me { background: #0b2f57; align-self: flex-end; }
    #ua-log a { color: #9cc7ff; }
    #ua-box input, #ua-box textarea { box-sizing: border-box; width: 100%; margin: 0 0 6px; padding: 8px; background: #fff; color: #000; border: 0; border-radius: 6px; font: inherit; }
    #ua-box button { padding: 6px 10px; margin: 0 4px 6px 0; background: #504562; color: #fff; border: 1px solid #fff; border-radius: 6px; cursor: pointer; }
  `;
  document.head.appendChild(style);

  document.body.insertAdjacentHTML("beforeend", `
    <button id="ua-btn" type="button">💬 Help</button>
    <div id="ua-box" hidden>
      <strong>Uttom's Assistant</strong>
      <div id="ua-log" aria-live="polite"></div>
      <div id="ua-quick">
        <button type="button">About</button><button type="button">Skills</button>
        <button type="button">Education</button><button type="button">Projects</button>
        <button type="button">Contact</button>
      </div>
      <form id="ua-chat"><input id="ua-q" placeholder="Ask a question..." aria-label="Question" autocomplete="off"></form>
      <details>
        <summary>Send a message</summary>
        <form id="ua-mail">
          <input name="name" placeholder="Name" aria-label="Name" required>
          <input name="email" type="email" placeholder="Email" aria-label="Email" required>
          <textarea name="message" rows="3" placeholder="Message" aria-label="Message" required></textarea>
          <button type="submit">Send by email</button>
        </form>
      </details>
    </div>`);

  // Answers: [words to look for, reply, page link]
  const answers = [
    [/about|who/i, "Uttom Roy studies Global IT Engineering and enjoys web development and machine learning.", "uttom.html#about"],
    [/skill|html|css|java|python|django|machine/i, "Skills: HTML5, CSS, JavaScript, Python, Django and Machine Learning.", "uttom.html#skills"],
    [/educat|study|university|degree/i, "M.Sc. at Kyungsung University (2026 to present) and B.Sc. from HSTU (2018 to 2023).", "uttom.html#education"],
    [/project|azure|github|work/i, "See the Azure cloud project on the Projects page.", "projects/project.html"],
    [/contact|email|mail|whatsapp|facebook|phone/i, "Email " + EMAIL + " or use the message form below.", "uttom.html#contact-info"],
    [/help|hi|hello/i, "Hello! Ask me about skills, education, projects or contact.", ""]
  ];

  const $ = id => document.getElementById(id);
  function say(text, link, mine) {
    const bubble = document.createElement("div");
    bubble.textContent = text + " ";
    if (mine) bubble.className = "me";
    if (link) {
      const a = document.createElement("a");
      a.href = root + link;
      a.textContent = "Open";
      bubble.appendChild(a);
    }
    $("ua-log").appendChild(bubble);
    $("ua-log").scrollTop = $("ua-log").scrollHeight;
  }
  function ask(question) {
    say(question, "", true);
    const found = answers.find(item => item[0].test(question));
    if (found) say(found[1], found[2]);
    else say("Sorry, I don't know that. Please send a message below.");
  }

  say(location.pathname.includes("project")
    ? "Hi! You are on the Projects page. Ask me about the projects."
    : "Hi! Ask me anything about this portfolio.");

  $("ua-btn").onclick = () => { $("ua-box").hidden = !$("ua-box").hidden; };
  $("ua-quick").onclick = e => { if (e.target.tagName === "BUTTON") ask(e.target.textContent); };
  $("ua-chat").onsubmit = e => {
    e.preventDefault();
    const q = $("ua-q").value.trim();
    if (q) ask(q);
    $("ua-q").value = "";
  };
  $("ua-mail").onsubmit = e => {
    e.preventDefault();
    const data = new FormData(e.target);
    const body = `Name: ${data.get("name")}\nEmail: ${data.get("email")}\n\n${data.get("message")}`;
    location.href = `mailto:${EMAIL}?subject=${encodeURIComponent("Website message from " + data.get("name"))}&body=${encodeURIComponent(body)}`;
    say("Your email app should open. Press Send there to deliver the message.");
  };
})();
