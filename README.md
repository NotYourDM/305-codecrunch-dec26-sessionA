<h1 align="center">305 Codefest 'Build With Gemma' Project</h1>
<h3 align="center"><em> Chat forum implementation by Daniel and Julio </em></h3>

---

## Project Description




Welcome! This template gives you **everything judges expect in a submission**, already organized. You just fill in the blanks.

**Quick Start (5 minutes):**



---

## Repository Details

```
starter-hackathon-project/
├── README.md            ← your project's front page (this file — fill it in!)
├── devpost/             ← 🏆 how to submit on Devpost + write-up template
├── prototype/           ← ⚙️ how to document setup so judges can run your code
├── presentation/        ← 🎤 8-slide pitch structure + speaking guide
└── demo-video/          ← 🎬 2-minute video script + recording playbook
```

**Your submission needs 5 things** — each one has a full guide:

| # | Component | Guide | What's inside |
|---|-----------|-------|---------------|
| 1 | Project code + README | You are here 📍 | Fill-in template below |
| 2 | Devpost write-up | [devpost/README.md](devpost/README.md) | Step-by-step submission + copy-paste write-up template |
| 3 | Working prototype | [prototype/README.md](prototype/README.md) | Setup docs, .env safety, judge-proof fallbacks |
| 4 | Presentation | [presentation/README.md](presentation/README.md) | 8-slide structure, timing, Q&A prep, demo insurance |
| 5 | Demo video (2–3 min) | [demo-video/README.md](demo-video/README.md) | Timestamped script, recording & upload checklist |

> 💡 **Tip:** A simple, working, well-explained project beats a complex, broken one. Clarity over complexity — always.

---

<h1 align="center">✨ Your Project Starts Here ✨</h1>

> **How to use this template:** every section below has a 🧠 *why judges care*, a ✍️ *how to write it* (with sentence starters you can steal), and a real example. Delete the helper text once you've written yours — what's left IS your project README.

---

# 🏷 Project Name + Tagline

**🧠 Why judges care:** it's the first thing they read. A name + one vivid line can make them *want* to scroll down.

**✍️ How to write it:** name it like a product, not a homework assignment. Then add one line: **[Product] helps [who] do [what] by [how].**

| 😴 Plain | 🔥 Better |
|---------|-----------|
| "Hackathon Project — a flashcard app" | "**Cramless** — turn 80 pages of lecture notes into a study deck before your coffee gets cold ☕" |

🛠 *Stuck on a name?* Try https://namelix.com (AI name generator) or smash two words together (Snap+Chat, Insta+Gram...).

---

# 💡 Inspiration

As we developed the project, we wanted something accessible: a way for people to interact both with each other and with Gemma. We were inspired by Grok and its account in twitter, and thought it could be fun to be able to ping Gemma and have it respond.

Eventually, we were confronted with the realization that moderation takes a non-insignificant amount of time. It is genuinely enduring and often thankless work, and it is almost impossible for a moderator to moderate for all the time in even a single day.

---

# ⚡ What It Does

In this forum, Gemma, as well as other users, can make, reply to, and moderate messages.

Establish a username and make a post. Users can reply to each others' posts. Gemma will automatically review messages for offensive content and the like, and will impose a ban for a specific duration.

---

# 🔧 How We Built It

**🧠 Why judges care:** this is where technical judges check you actually built something. Specifics = credibility.

**✍️ How to write it:** don't just list logos — say one sentence about WHAT each piece does for you.

- **Frontend:** HTML — *forum board, notification system, and moderation tools*
- **Backend:** Python (kagglehub and pytorch) — *delivers messages to and from Gemma*
- **AI / APIs:** Kagglehub — *used to interact with Gemma*
- **Database:** local — **
- **Design / Team tools:** Visual Studio Code, GitHub Projects, and a nonzero number of folded paper hats.

---

# 🧗 Challenges We Ran Into

- Maintaining the forum running

- Gemma itself is not perfect. It often misjudged a message's intent or gave the opposite judgement. It took over 30 test messages, adjusting the pseudo-"system" prompt, to get Gemma on the right track, giving us better judgements, shorter reasonings, and less misinterpretations of user intention.

**🧠 Why judges care:** this is the most HUMAN section. Struggle + fix = a team that can actually ship.

**✍️ How to write it:** use the formula **"We hit X → we tried Y → we landed on Z."** Never write "we faced many challenges" — name ONE real one.

**Example:** *"Our AI kept turning definitions into riddles 🙃. We rewrote the prompt 14 times, then added a validation pass that rejects any card without a clear answer. Card quality went from 'meme material' to 'actually useful.'"*

---

# 🏅 Accomplishments That We're Proud Of

**🧠 Why judges care:** confidence is contagious. This is your highlight reel — own it.

**✍️ How to write it:** numbers and firsts. "First time any of us deployed an app", "works end-to-end in 9 seconds", "survived 25 test uploads without crashing".

**Example:** *"In 12 hours, four people who met at check-in shipped a working AI product — deployed, demoed, and already used by 6 classmates sitting near us."*

---

# 📚 What We Learned

**🧠 Why judges care:** hackathons are learning events — judges literally score growth at student events.

**✍️ How to write it:** one technical lesson + one team lesson beats five vague ones.

**Example:** *"Technical: prompt engineering is 10% writing and 90% testing. Team: assigning one 'integration owner' in hour two saved us from merge hell at 3 AM."*

---

# 🔮 What's Next

**🧠 Why judges care:** it shows the idea has a life after tonight — that's what "potential" scores mean.

**✍️ How to write it:** 3 steps max, increasing ambition. **Next week → next semester → the dream.**

**Example:**
- *Next week:* shareable deck links
- *Next semester:* pilot with FIU study groups
- *The dream:* the default study tool for every intro course in Florida

---

# 👥 Team Members

**🧠 Why judges care:** they want to know who did what — and so do future recruiters reading your repo.

**✍️ How to write it:** name, role, one thing they owned, link. Make each person findable!

**Example:**

| Name | Role | Owned | Find them |
|------|------|-------|-----------|
| Julio | Frontend | Forum UI and functionality | [GitHub](https://github.com/) · [LinkedIn](https://linkedin.com/) |
| Daniel | Backend / AI | Prompt pipeline | [GitHub](https://github.com/NotYourDM) · [LinkedIn](https://linkedin.com/) |

---

# ✅ Final Submission Checklist

Check everything off before the deadline:

- [ ] Repository is **public**
- [ ] Main README filled in (this file)
- [ ] Code pushed and runs (or prototype is well-demonstrated)
- [ ] [devpost/README.md](devpost/README.md) completed and copied to Devpost
- [ ] [prototype/README.md](prototype/README.md) has working setup steps
- [ ] Slides ready ([presentation/README.md](presentation/README.md))
- [ ] Demo video recorded & uploaded ([demo-video/README.md](demo-video/README.md))
- [ ] All links work in incognito mode (test them!)
- [ ] Submitted on Devpost **before the deadline**

---

# 🛠 Helpful Resources

**Writing & READMEs**
- README Generator — https://readme.so/
- GitHub README Guide — https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes
- Awesome README examples — https://github.com/matiassingers/awesome-readme

**Visuals**
- Excalidraw (architecture diagrams) — https://excalidraw.com
- GifCap (record a product GIF in-browser) — https://gifcap.dev
- Shields.io (README badges) — https://shields.io

**Pitch & Submission**
- Google Slides — https://docs.google.com/presentation/
- Canva Pitch Templates — https://www.canva.com/presentations/templates/pitch-deck/
- Devpost — https://devpost.com/

**Free builder tools**
- Google Cloud Free Tier — https://cloud.google.com/free
- Vercel (free hosting) — https://vercel.com
- MLH Hacker Resources — https://hackp.ac/resources

---

<p align="center"><strong>Built with ❤️ by the Hack University community. No prior experience required — just show up and build.</strong></p>

