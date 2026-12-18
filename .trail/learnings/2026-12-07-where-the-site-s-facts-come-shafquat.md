---
title: "Where the site's facts come from and the shafyworks setup"
author: Shafquat
date: 2026-12-07
branch: main
cost: { minutes: 70, tokens: 804302 }
id: l-e18754bf
scope: repo
status: active
src: agent
touches:
  - components/Projects.tsx
  - components/About.tsx
  - app/layout.tsx
  - components/Nav.tsx
  - public/projects/otto_logo.svg
  - resume/build.py
  - public/resume.pdf
---

LinkedIn is the source of truth for titles and skills (it now says Full Stack Developer, with React and Docker), so components/Hero.tsx, About.tsx, Experience.tsx and app/layout.tsx use that, not the older resume wording 'Back End Developer'. Items that exist only on the resume (Nett Dating, NFC jewellery app, vin_scanner, custom_calendar, Streamlit proofs of concept, education) are kept because LinkedIn does not list them. SetNest stays described as a junior backend role under a senior developer, as on both LinkedIn and the resume, even though the user files it under Flutter. Hearsay is the user's personal project and is NOT under shafyworks (confirmed), so it keeps the Personal badge in components/Projects.tsx; only Wristdex and Hands:Off carry the shafyworks badge. shafyworks is the user's own studio and publisher of Wristdex and Hands:Off; components/Shafyworks.tsx carries the facts a Play Console reviewer needs (package names, status, privacy and delete-your-data links, support email). Wristdex now has its own Firebase site (wristdex-app.web.app and /privacy, effective 8 Dec 2026, because v1.0.1 adds Firebase Analytics and Crashlytics) and the old hands-off-6e643.web.app/wristdex-privacy URL is gone from this site; Hands:Off's site and policy pages now live on handsoff.web.app (/privacy, /delete-account), moved from hands-off-6e643.web.app on 19 Dec 2026, and every Hands:Off link in this portfolio uses handsoff.web.app. None of them are on this site, and the user will leave them as they are except for swapping their contact details and website to point at this portfolio site once it is deployed (a separate deploy of that project). Wristdex has no store link yet and Hands:Off links to its Play open-testing page, so update both once they are live. Public contact email is shafquatali93@gmail.com; do not put the work address on the site.
public/resume.pdf backs the Resume button in components/Nav.tsx and is printed from resume/resume.html with headless Chrome, because no PDF library is installed on the machine (reportlab is missing) and Chrome gives clean text and one-page A4 control. Edit the HTML and reprint rather than editing the PDF; keep it to one page, check with a page count of 1. The resume carries the user's phone number and is publicly downloadable from the live site, which the user accepted. The Otto logo (public/projects/otto_logo.svg) was recreated by hand from the real splash screen because the repo only had the default Flutter icon, and Throughline's logo is an original mark in the portfolio's green; neither is an official brand asset.


Update 8 Dec: both apps are in Closed testing on Google Play. Each shafyworks card shows only two links, 'Get it on Google Play' (the play.google.com/apps/testing/<package> opt-in URL) and 'Website' (the app's homepage), because the homepages already link to privacy, delete-your-data and the Hands:Off setup guide; the /app paths do not exist (404), so do not link them. Swap the opt-in URLs for store URLs once the apps are public.

## Decided
Three one-page resumes are generated from resume/build.py: Flutter (Omgiva, Librish, Nett Dating, Hearsay, Throughline), Python and AI (Throughline, Otto, SetNest backend, Hearsay) and Portfolio (shafyworks first, then Omgiva as the frontend project, SetNest as the backend project, Hearsay, Throughline). The Portfolio one is copied to public/resume.pdf, so it is what the Resume button serves. SetNest is kept as a backend project in every resume and never claimed as Flutter work, because LinkedIn and the old resume describe the user's role there as junior backend on Node.js. Hearsay is labelled a personal project, not part of shafyworks. All three show the portfolio URL in the header.
Resumes are tuned against Naukri's analyser: a section headed exactly 'Skills' (not 'Technical Skills' or 'Flutter Skills'), US spellings (jewelry, optimize), no hyphenated words that can break across a line, no repeated words or phrases (it flagged 'built', 'code', 'recording', 'closed testing on Google'), each bullet starting with a plain past-tense verb, and the education line short enough not to wrap (a wrapped 'Uttar Pradesh' was read as a duplicated word). The 250-500 words per page warning is ignored on purpose; the user wants a full page.

## Watch out
Edit the data in build.py and rerun it; do not edit the PDFs. Each must stay on one A4 page (the script prints the page count). After regenerating, copy the Portfolio PDF to public/resume.pdf again, and pushing to main triggers a Vercel production deploy. The Wristdex and Hands:Off homepages already link to this site; their repos are separate and deployed on Firebase.

In the code: resume/build.py, resume/README.md, public/resume.pdf, components/Nav.tsx
Never invent metrics. Ask the user for real figures. In the code: resume/build.py

## Tried and ruled out
Starting Key Projects bullets with a verb before the bold project name ('Developed ThroughLine (...)') made the verb check fail on the Python resume, while name-first bullets ('ThroughLine (...): Developed ...') passed, so the name-first form is kept there. Adding bare counts (2 stores, 4 agents) did not clear 'Quantify your impact'; it needs percentage-style outcomes. The only honest percentages available are 88.9% Ragas faithfulness and 768 of 774 tests passing (99.2%); the real SetNest database cost drop is unknown and must come from the user.


Update 14 Dec: the user said there is no measurable SetNest database cost drop, so the claim 'helped lower database costs' was removed from all three resumes (resume/build.py), the About and Experience sections and the SetNest card. SetNest bullets now say only that queries and database access were tuned. Do not reintroduce a cost-reduction claim unless the user supplies a real figure.
