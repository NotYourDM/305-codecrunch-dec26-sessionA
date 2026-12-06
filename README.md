<h1 align="center">305 Codefest 'Build With Gemma' Project</h1>
<h3 align="center"><em> Chat forum implementation by Daniel and Julio </em></h3>



---

## Repository Details



**Your submission needs 5 things** — each one has a full guide:

| # | Component | Guide | What's inside |
|---|-----------|-------|---------------|
| 1 | Project code + README |...|
| 2 | Devpost write-up | [devpost/README.md](devpost/README.md) | Step-by-step submission + copy-paste write-up template |
| 3 | Working prototype | [prototype/README.md](prototype/README.md) | Setup docs, .env safety, judge-proof fallbacks |
| 4 | Presentation | [[presentation/README.md](presentation/README.md)](https://docs.google.com/presentation/d/1KWt-1k0xNHUt-_SNT4_2u8cMcmVvEH9VQpmqebWfPAI/edit?usp=sharing) | 8-slide structure, timing, Q&A prep, demo insurance |
| 5 | Demo video (2–3 min) | [[demo-video/README.md](demo-video/README.md)](https://youtu.be/SMYwJSVSA4s?si=MQh8RjlUsfY_mae8) | Timestamped script, recording & upload checklist |


---

# 🏷 Dumblogs + A local server-based forum for everyone connected to a local wifi, integrated with an AI assistant.

---


# 💡 Inspiration

As we developed the project, we wanted something accessible: a way for people to interact both with each other and with Gemma. We were inspired by Grok and its Twitter account, and thought it would be fun to ping Gemma and have it respond. Except instead of a large social media website, this is a simple app that is run locally on a server within a computer and is accessible to everyone connected to the local WiFi, such as a company office, a campus, a home, etc.

Eventually, we realized moderation takes a non-insignificant amount of time. It is genuinely enduring and often thankless work, and it is almost impossible for a moderator to moderate for all the time in even a single day.

---

# ⚡ What It Does

In this forum, Gemma, as well as other users, can make, reply to, and moderate messages.

Establish a username and make a post. Users can reply to each other's posts. Gemma will automatically review messages for offensive content and the like, and will impose a ban for a specific duration.

---

# 🔧 How We Built It

- **Frontend:** HTML — *forum board, notification system, and moderation tools*
- **Backend:** Python (kagglehub and pytorch) — *delivers messages to and from Gemma*
- **AI / APIs:** Kagglehub — *used to interact with Gemma*
- **Database:** local — **
- **Design / Team tools:** Visual Studio Code, GitHub Projects, and a nonzero number of folded paper hats.

---

# 🧗 Challenges We Ran Into

- Maintaining the forum running

- Gemma itself is not perfect. It often misjudged a message's intent or gave the opposite judgment. It took over 30 test messages, adjusting the pseudo-"system" prompt, to get Gemma on the right track, giving us better judgments, shorter reasoning, and fewer misinterpretations of user intention.
  
---

# 🏅 Accomplishments That We're Proud Of

We managed to get a local server running and a website that, so far, is not laggy. I also really like how dark mode turned out, and how the moderation features are straightforward and effective. We are proud as well of the AI integration, making the project up-to-date with modern moderation and chatting features.

---

# 📚 What We Learned

We learned a lot throughout this project. We learned how to locally run an AI that could be connected through a user (replicating what Grok does on X/Twitter). Also, we learned how to run a local server and how simple the process was.

---

# 🔮 What's Next

We would like to be able to also have an open server that is accessible to everyone in the world, so that this can be used as a social media that has the feature of being locally run.

As for the forum itself, we may implement further cybersecurity measures, as there are barely any in place at the moment.
We would also add user logins and passwords, along with possible two-factor authentication.
Finally, we would like some way to attach files or links to files, and be able to display images in the forum.

---

| Name | Role | Owned | Find them |
|------|------|-------|-----------|
| Julio | Frontend / Server | Forum UI and functionality | [GitHub](https://github.com/JACRgit90485) · [LinkedIn](https://linkedin.com/juliocardero) |
| Daniel | Backend / AI | Prompt pipeline | [GitHub](https://github.com/NotYourDM) · [LinkedIn](https://linkedin.com/daniel-mullane-671690454) |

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
- Google Slides — [[https://docs.google.com/presentation/](https://docs.google.com/presentation/d/1KWt-1k0xNHUt-_SNT4_2u8cMcmVvEH9VQpmqebWfPAI/edit?usp=sharing)]

**Free builder tools**
- Google Cloud Free Tier — https://cloud.google.com/free
- Vercel (free hosting) — https://vercel.com
- MLH Hacker Resources — https://hackp.ac/resources

---

<p align="center"><strong>Built with ❤️ by the Hack University community. No prior experience required — just show up and build.</strong></p>

