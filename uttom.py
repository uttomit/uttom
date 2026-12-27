"""Creates Uttom Roy's portfolio website. Run: python build_site.py"""
from pathlib import Path

# The content of each web page and stylesheet
FILES = {}

# ---------- uttom.html ----------
FILES['uttom.html'] = r'''<!DOCTYPE html>
<html lang="en">
<!-- Step 1: Page settings, title and stylesheet link -->
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Uttom Roy’s portfolio showcasing skills and interests in HTML5, CSS, JavaScript, Python, Django and machine learning.">
  <title>Uttom Roy | Personal Portfolio</title>
  <link rel="stylesheet" href="uttom.css">
</head>
<body>
  <!-- Step 2: Heading -->
  <div id="header">
    <h3>UTTOM ROY</h3>
  </div>

  <!-- Navigation menu -->
  <nav id="navbar" aria-label="Main navigation">
    <ul>
      <li><a href="#education">Education</a></li>
      <li><a href="#about">About me</a></li>
      <li><a href="#skills">Skills</a></li>
      <li><a href="#contact-info">Contact</a></li>
      <li><a href="projects/project.html">Projects</a></li>
    </ul>
  </nav>

  <main>
    <!-- Step 3: Home: introduction and profile card -->
    <section class="hero container" id="home">
      <div>
        <div class="eyebrow">Personal portfolio</div>
        <h1>Hi, I’m<br>UTTOM ROY.</h1>
        <p class="intro">I enjoy creating web pages with Python, HTML and CSS, and exploring how machine learning can solve real-world problems.</p>
        <div class="actions">
          <a class="btn primary" href="#contact-info">Contact me</a>
          <a class="btn" href="#about">Learn more</a>
        </div>
      </div>
      <aside class="profile-card" aria-label="Profile">
        <img class="avatar" src="photo/uttom.jpg" alt="Portrait of UTTOM ROY">
        <h2>UTTOM ROY</h2>
        <p>HTML5 · CSS · JavaScript · Python · Django · Machine Learning</p>
      </aside>
    </section>

    <!-- Step 4: About me -->
    <section class="container" id="about">
      <div class="section-heading">
        <h2>About me</h2>
      </div>
      <div class="about-panel">
        <p>I’m interested in building clean, useful and responsive web experiences. I work with front-end technologies such as HTML5, CSS and JavaScript, and use Python and Django to develop back-end applications. I’m also expanding my knowledge of machine learning. I enjoy learning new technologies, experimenting with ideas and turning concepts into practical projects.</p>
      </div>
    </section>

    <!-- Step 5: Interests and skills cards -->
    <section class="container" id="skills">
      <div class="section-heading">
        <h2>Interests &amp; skills</h2>
        <p>Technologies and areas I enjoy exploring.</p>
      </div>
      <div class="cards" id="slider">
        <article class="skill-card">
          <div class="skill-icon">H5</div>
          <h3>HTML5</h3>
          <p>Structuring web pages with clear, semantic and accessible markup.</p>
        </article>
        <article class="skill-card">
          <div class="skill-icon">CSS</div>
          <h3>CSS</h3>
          <p>Designing clean and responsive layouts for different screen sizes.</p>
        </article>
        <article class="skill-card">
          <div class="skill-icon">JS</div>
          <h3>JavaScript</h3>
          <p>Learning to add interactivity and dynamic behaviour to web pages.</p>
        </article>
        <article class="skill-card">
          <div class="skill-icon">Py</div>
          <h3>Python</h3>
          <p>Writing Python programs, exploring automation and working with data.</p>
        </article>
        <article class="skill-card">
          <div class="skill-icon">Dj</div>
          <h3>Django</h3>
          <p>Learning to build database-driven web applications with Python.</p>
        </article>
        <article class="skill-card">
          <div class="skill-icon">ML</div>
          <h3>Machine Learning</h3>
          <p>Exploring how intelligent systems learn from data.</p>
        </article>
      </div>
      <div class="slide-buttons">
        <button class="btn" type="button" id="prev">Previous</button>
        <button class="btn" type="button" id="next">Next</button>
      </div>
    </section>

    <!-- Step 6: Education history -->
    <section class="container" id="education">
      <div class="section-heading">
        <h2>Education</h2>
        <p>From food and process engineering to information technology.</p>
      </div>
      <div class="education-list">
        <article class="education-card">
          <div class="education-top">
            <h3>Kyungsung University, 309, Suyeong-ro, Nam-gu, Busan, South Korea</h3>
            <span class="education-date">2026 – Present</span>
          </div>
          <p><strong>M.Sc. in Global IT Engineering</strong></p>
          <p>Currently developing my technical knowledge and practical skills in information technology, programming and emerging technologies, building on my previous studies to prepare for a career in IT.</p>
        </article>
        <article class="education-card">
          <div class="education-top">
            <h3>Hajee Mohammad Danesh Science and Technology University (HSTU), Dinajpur-5200, Bangladesh</h3>
            <span class="education-date">2018 – 2023</span>
          </div>
          <p><strong>B.Sc. in Food and Process Engineering</strong></p>
          <p>I studied food processing, quality control and industrial operations. Computer application courses introduced me to HTML, CSS, C, C++ and Python, and sparked my interest in technology.</p>
          <p>During my internship at <strong>Rani Food Industries Limited</strong>, I explored how IT can support food manufacturing, including SQL databases for records, IoT sensors for monitoring temperature, humidity and moisture, and computer vision for detecting defects. I also saw opportunities for Python automation and machine learning, which motivated me to pursue further studies in IT.</p>
        </article>
        <article class="education-card">
          <div class="education-top">
            <h3>Dhaka Residential Model College (DRMC), Mohammadpur, Dhaka-1207, Bangladesh</h3>
            <span class="education-date">2012 – 2017</span>
          </div>
          <p><strong>Secondary and Higher Secondary Education</strong></p>
          <p>I completed my SSC in 2015 and HSC in 2017. These years built my foundation in education, discipline, character, patriotism and community service, with memorable experiences in academics and on the playground.</p>
        </article>
      </div>
    </section>

    <!-- Step 7: Message form -->
    <section class="container" id="contact">
      <div class="section-heading">
        <h2>Send me a message</h2>
        <p>Have a question or want to connect? Feel free to contact me.</p>
      </div>
      <div class="contact-grid">
        <div class="contact-panel">
          <form id="contactForm">
            <label for="name">Name
              <input id="name" name="name" type="text" placeholder="Your name" required>
            </label>
            <label for="email">Email
              <input id="email" name="email" type="email" placeholder="Your email address" required>
            </label>
            <label for="message">Message
              <textarea id="message" name="message" placeholder="Write your message..." required></textarea>
            </label>
            <button class="btn primary" type="submit">Send message</button>
            <p class="form-note">This opens your email app with the message ready to send. It does not store messages on this website.</p>
          </form>
        </div>
      </div>
    </section>
  </main>

  <!-- Step 8: Footer: find me, contact and social media -->
  <footer id="contact-info">
    <div class="contact">
      <div class="contact-box round-box">
        <h2>Find Me</h2>
        <a href="https://maps.app.goo.gl/snswR8ksyNzPuUsT7" target="_blank" rel="noopener noreferrer"><img src="photo/location.png" alt="Location"></a>
      </div>
      <div class="contact-box email-box">
        <h2>Contact</h2>
        <a href="mailto:uttomite@gmail.com"><img src="photo/email.png" alt="Send email"></a>
        <a class="email-text" href="mailto:uttomite@gmail.com">uttomite@gmail.com</a>
      </div>
      <div class="contact-box">
        <h2>Stay connected</h2>
        <div class="icon-row">
          <a href="https://www.facebook.com/uttomit/" target="_blank" rel="noopener noreferrer"><img src="photo/facebook.png" alt="Facebook"></a>
          <a href="https://www.instagram.com/uttomit/" target="_blank" rel="noopener noreferrer"><img src="photo/instagram.png" alt="Instagram"></a>
          <a href="https://www.linkedin.com/in/uttomroy/" target="_blank" rel="noopener noreferrer"><img src="photo/linkedin.png" alt="LinkedIn"></a>
          <a href="https://wa.me/8801810230000" target="_blank" rel="noopener noreferrer"><img src="photo/whatsapp.png" alt="WhatsApp"></a>
        </div>
      </div>
    </div>
  </footer>

  <!-- Copyright box -->
  <div class="copyright">© <span id="year"></span> Uttom Roy. Built with curiosity and code.</div>

  <!-- Step 9: Welcome button: stays on the left side, click to go to the top -->
  <div class="fix-me"><a class="button" href="#header">Welcome</a></div>

  <!-- Step 10: JavaScript: shows the current year and opens the email app -->
  <script>
    document.getElementById("year").textContent = new Date().getFullYear();
    document.getElementById("contactForm").addEventListener("submit", function (event) {
      event.preventDefault();
      const name = document.getElementById("name").value.trim();
      const email = document.getElementById("email").value.trim();
      const message = document.getElementById("message").value.trim();
      const subject = encodeURIComponent("Website message from " + name);
      const body = encodeURIComponent(
        "Name: " + name + "\nEmail: " + email + "\n\nMessage:\n" + message
      );
      window.location.href = "mailto:uttomite@gmail.com?subject=" + subject + "&body=" + body;
    });

    // Skill slideshow: moves one box every 2.5 seconds
    const slider = document.getElementById("slider");
    function slide(direction) {
      const step = slider.querySelector(".skill-card").offsetWidth + 14;
      const end = slider.scrollWidth - slider.clientWidth - 5;
      if (direction > 0 && slider.scrollLeft >= end) {
        slider.scrollTo({ left: 0, behavior: "smooth" });
      } else if (direction < 0 && slider.scrollLeft <= 5) {
        slider.scrollTo({ left: slider.scrollWidth, behavior: "smooth" });
      } else {
        slider.scrollBy({ left: direction * step, behavior: "smooth" });
      }
    }
    document.getElementById("next").addEventListener("click", () => slide(1));
    document.getElementById("prev").addEventListener("click", () => slide(-1));
    setInterval(() => {
      if (!slider.matches(":hover")) slide(1);
    }, 2500);
  </script>
</body>
</html>
'''

# ---------- uttom.css ----------
FILES['uttom.css'] = r'''/* Step 1: Colours used across the page */
:root {
  --black: #45424f;
  --surface: #121212;
  --navy: #121212;
  --navy-light: #0b2f57;
  --white: #ffffff;
  --gray: #bdbdbd;
  --line: #2e2e2e;
  --bar: #504562; /* header and footer colour */
}

/* Step 2: Basic page settings */
* { box-sizing: border-box; }
html { scroll-behavior: smooth; scroll-padding-top: 64px; }
body { margin: 0; background: var(--black); color: var(--white); font-family: system-ui, -apple-system, "Segoe UI", Arial, sans-serif; line-height: 1.6; }
a { color: inherit; text-decoration: none; }
a:focus-visible, button:focus-visible { outline: 2px solid var(--white); outline-offset: 3px; }
.container { width: min(960px, calc(100% - 32px)); margin: 0 auto; }

/* Step 3: Header and menu bar */
#header { background: var(--bar); margin: 5px; height: 60px; border-radius: 5px; display: flex; align-items: center; justify-content: center; }
#header h3 { margin: 0; font-size: 1.8rem; letter-spacing: .06em; }
#navbar { position: sticky; top: 0; z-index: 10; margin: 5px; }
#navbar ul { list-style-type: none; margin: 0; padding: 10px 5px; text-align: center; background: var(--navy-light); border: 1px solid var(--line); border-radius: 5px; }
#navbar li { display: inline-block; margin: 0 12px; }
#navbar a:hover { color: #000; background: #fff; }

/* Step 4: Sections: spacing and headings */
section { padding: 40px 0; }
.section-heading { margin-bottom: 18px; }
.section-heading h2 { font-size: 1.7rem; margin: 2px 0; }
.section-heading p { color: var(--gray); margin: 0; }
.eyebrow { color: var(--gray); font-size: .85rem; }

/* Step 5: Hero: intro text, buttons and profile card */
.hero { display: grid; grid-template-columns: 1.4fr .8fr; gap: 40px; align-items: center; padding: 56px 0 40px; }
h1 { font-size: clamp(2.3rem, 6vw, 3.8rem); line-height: 1.08; margin: 8px 0 14px; }
.intro { color: var(--gray); max-width: 540px; margin: 0; }
.actions { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 22px; }
.btn { display: inline-block; padding: 10px 18px; border: 1px solid var(--white); border-radius: 6px; background: transparent; color: var(--white); font: inherit; font-weight: 700; cursor: pointer; }
.btn.primary { background: var(--white); color: var(--black); }
.btn:hover { background: var(--navy-light); color: var(--white); }
.profile-card { background: var(--navy); border-radius: 12px; padding: 22px; text-align: center; }
.avatar { display: block; width: 160px; height: 160px; margin: 0 auto 14px; border-radius: 50%; object-fit: cover; object-position: center 28%; border: 3px solid var(--white); }
.profile-card h2 { margin: 0; font-size: 1.2rem; }
.profile-card p { color: var(--gray); margin: 4px 0 0; font-size: .9rem; }

/* Step 6: Cards: about, form and skill boxes */
.about-panel, .contact-panel, .skill-card, .education-card { background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 20px; }
.about-panel p, .skill-card p, .education-card p { color: var(--gray); margin: 0; }
.cards { display: flex; gap: 14px; overflow-x: auto; padding: 14px; scroll-snap-type: x mandatory; scroll-padding: 0 14px; scrollbar-width: none; }
.skill-icon { display: inline-block; min-width: 42px; padding: 6px 8px; border-radius: 6px; background: var(--navy); text-align: center; font-weight: 800; }
.skill-card h3 { margin: 10px 0 4px; font-size: 1.05rem; }
.skill-card p { font-size: .93rem; }

/* Skill slideshow: larger and bolder when the cursor touches a box */
.skill-card { flex: 0 0 calc((100% - 28px) / 3); scroll-snap-align: start; transition: transform .25s; }
.skill-card:hover { transform: scale(1.06); border-color: var(--white); }
.skill-card h3, .skill-card p, .skill-icon { transition: font-size .25s; }
.skill-card:hover h3 { font-size: 1.3rem; font-weight: 900; }
.skill-card:hover p { font-size: 1.05rem; font-weight: 700; color: var(--white); }
.skill-card:hover .skill-icon { font-size: 1.2rem; font-weight: 900; }
.slide-buttons { display: flex; justify-content: center; gap: 12px; margin-top: 8px; }

/* Step 7: Education: cards with a navy left border */
.education-list { display: grid; gap: 14px; }
.education-card { border-left: 4px solid var(--navy-light); }
.education-top { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 6px 14px; }
.education-card h3 { margin: 0; font-size: 1.08rem; }
.education-date { color: var(--gray); font-size: .88rem; }
.education-card p { margin-top: 8px; font-size: .95rem; }
.education-card strong { color: var(--white); }

/* About me and Education: larger and bolder when the cursor touches a box */
.about-panel, .education-card { transition: transform .25s; }
.about-panel:hover, .education-card:hover { transform: scale(1.04); border-color: var(--white); }
.education-card:hover { border-left-color: var(--white); }
.about-panel:hover p, .education-card:hover p { color: var(--white); font-weight: 600; }
.about-panel:hover p { font-size: 1.1rem; }
.education-card:hover p { font-size: 1.02rem; }
.education-card:hover h3 { font-size: 1.18rem; font-weight: 900; }

/* Step 8: Contact form: inputs and message box */
.contact-grid { max-width: 560px; }
form { display: grid; gap: 12px; }
label { font-size: .9rem; font-weight: 700; }
input, textarea { display: block; width: 100%; margin-top: 5px; padding: 10px 12px; background: var(--black); color: var(--white); border: 1px solid #555; border-radius: 6px; font: inherit; }
input:focus, textarea:focus { outline: 2px solid var(--white); border-color: transparent; }
textarea { min-height: 110px; resize: vertical; }
.form-note { color: var(--gray); font-size: .82rem; margin: 0; }

/* Step 9: Footer: smaller sections */
footer { margin: 32px 5px 5px; padding: 10px; background: var(--bar); border-radius: 5px; text-align: center; }
.contact { display: flex; flex-wrap: wrap; justify-content: center; align-items: center; gap: 12px; max-width: 720px; margin: 0 auto; }
.contact-box { flex: 1 1 180px; padding: 6px; }
.round-box { flex: 0 1 150px; border: 1px solid var(--white); border-radius: 16px; }
.contact h2 { margin: 0 0 2px; font-size: 1rem; }
.contact a { display: inline-flex; align-items: center; justify-content: center; gap: 6px; padding: 4px; border-radius: 999px; font-size: .85rem; font-weight: 700; }
.contact img { width: 24px; height: 24px; object-fit: contain; }
.icon-row { display: flex; justify-content: center; gap: 8px; }
.email-box { display: flex; flex-direction: column; align-items: center; }

/* Separate copyright box */
.copyright { margin: 5px; padding: 10px; background: var(--bar); border-radius: 5px; text-align: center; font-size: .85rem; }

/* Icons turn navy blue when the cursor touches them */
.contact a:hover { background: var(--white); }
.contact a:hover img { filter: brightness(0) saturate(100%) invert(9%) sepia(98%) saturate(7404%) hue-rotate(247deg) brightness(94%) contrast(117%); }

/* Email address: underline only on hover */
.contact a.email-text:hover { background: transparent; text-decoration: underline; text-underline-offset: 4px; }

/* Step 10: Welcome button: fixed on the left side */
.fix-me { position: fixed; top: 40%; left: 2px; z-index: 20; }
.button { padding: 7px 12px; background: var(--navy); color: var(--white); border: 1px solid var(--white); border-radius: 6px; font-size: .85rem; transition: .2s; }
.button:hover, .button:focus { background: var(--white); color: var(--navy); }

/* Step 11: Responsive layout for tablets and phones */
@media (max-width: 760px) {
  .hero { grid-template-columns: 1fr; gap: 24px; padding-top: 32px; }
  .skill-card { flex-basis: calc((100% - 14px) / 2); }
  html { scroll-padding-top: 96px; }
}
@media (max-width: 480px) {
  .skill-card { flex-basis: 100%; }
  #navbar li { margin: 0 7px; font-size: .85rem; }
}
'''

# ---------- projects/project.html ----------
FILES['projects/project.html'] = r'''<!DOCTYPE html>
<html lang="en">
<!-- Step 1: Page settings, title and stylesheet link -->
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Projects by Uttom Roy, including an Azure cloud project.">
  <title>Projects | Uttom Roy</title>
  <link rel="stylesheet" href="project.css">
</head>
<body>
  <main class="container">
    <!-- Step 2: Back to Home button -->
    <a class="button back-button" href="../uttom.html">← Back to Home</a>

    <!-- Step 3: Page heading -->
    <h1>My Projects</h1>
    <p class="intro">A collection of my learning and practical work.</p>

    <!-- Step 4: Project cards -->
    <section class="cards">
      <article class="card">
        <span class="tag">Microsoft Azure</span>
        <h2>Azure Cloud Final Project</h2>
        <p>My final cloud computing project, exploring Microsoft Azure services and deployment.</p>
        <a class="button" href="https://github.com/uttomit/cloud-final-2026512878" target="_blank" rel="noopener noreferrer">View on GitHub</a>
      </article>

      <article class="card">
        <span class="tag">Coming soon</span>
        <h2>More Projects</h2>
        <p>We are working on it.</p>
      </article>
    </section>

    <!-- Step 5: Thank-you message and Contact button -->
    <p class="thank-you">Thank you for visiting!</p>
    <a class="button" href="../uttom.html#contact-info">Contact</a>
  </main>
</body>
</html>
'''

# ---------- projects/project.css ----------
FILES['projects/project.css'] = r'''/* Step 1: Colours */
:root {
  --black: #45424f;
  --navy: #001f3f;
  --navy-light: #0b2f57;
  --white: #ffffff;
  --gray: #bdbdbd;
}

/* Step 2: Basic page settings */
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: system-ui, -apple-system, "Segoe UI", Arial, sans-serif; background: var(--black); color: var(--white); line-height: 1.5; }
.container { max-width: 760px; margin: 0 auto; padding: 24px 16px; text-align: center; }

/* Step 3: Heading */
h1 { font-size: 1.9rem; }
.intro { color: var(--gray); margin: 2px 0 18px; }

/* Step 4: Project cards */
.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 14px; text-align: left; }
.card { background: var(--navy); padding: 18px; border-radius: 10px; border: 1px solid transparent; }
.card h2 { margin: 4px 0; font-size: 1.15rem; }
.tag { color: var(--gray); font-size: .82rem; font-weight: 700; }

/* Step 5: Buttons */
.button { display: inline-block; margin-top: 12px; padding: 8px 16px; background: var(--navy); color: var(--white); border: 1px solid var(--white); border-radius: 6px; text-decoration: none; font-weight: 700; }
.back-button { display: table; margin: 0 0 16px; }

/* Step 6: Thank-you message */
.thank-you { margin-top: 24px; font-weight: 700; }

/* Step 7: Same highlight when the cursor touches a box */
.card, .button { transition: transform .25s, border-color .25s; }
.card:hover, .button:hover, .button:focus-visible { transform: scale(1.06); border-color: var(--white); font-weight: 900; }
.card:hover h2 { font-size: 1.3rem; font-weight: 900; }
.card:hover p, .card:hover .tag { color: var(--white); font-weight: 700; }
.button:hover, .button:focus-visible { background: var(--white); color: var(--navy); }
'''


def build(folder="website"):
    """Write every file into the website folder. Existing files are replaced."""
    root = Path(folder)
    for name, content in FILES.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        print("Created", path)
    # Put uttom.jpg, location.png, email.png, facebook.png, instagram.png,
    # linkedin.png and whatsapp.png in the photo folder
    (root / "photo").mkdir(exist_ok=True)


if __name__ == "__main__":
    build()