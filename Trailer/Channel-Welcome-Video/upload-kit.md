# YouTube upload kit: FlowPilot channel welcome video (trailer)

File: `flowpilot-welcome-trailer.mp4` (1:10, 1920x1080, animated with narration and burned-in captions, so it also works when it autoplays muted).
Category: Education. Audience: not made for kids. Visibility: Public (a channel trailer must be public).
Cover: `thumbnail.png` (the FlowPilot logo frame), or the channel banner art.

## Make it the channel trailer
After uploading: YouTube Studio, then **Customization**, then the channel home / layout settings, then **"Channel trailer for people who haven't subscribed"**, choose this video, and **Publish**. Steps can move around, so check Google's page if the menu looks different: https://support.google.com/youtube/answer/3219384

## Title (pick one, recommended first)
1. Welcome to FlowPilot: Learn Power Platform and Excel for Beginners
2. Learn Power Apps, Power Automate, Power BI and Excel from Scratch | FlowPilot
3. Power Platform for Beginners: What This Channel Is About

## Description (copy everything between the lines)
------------------------------------------------------------
Welcome to FlowPilot! This is where we learn Microsoft Power Platform, and Excel too, step by step, in plain English. No coding background needed.

🧩 What we cover
- Power Apps: build your own apps
- Power Automate: automate everyday work
- Power BI: understand your data
- Copilot Studio: create your own AI agents
- Excel: everyday spreadsheet skills

📅 What to expect
- A Power Apps for Beginners series. We start from the very first click, and each video builds on the one before, so you can follow along at your own pace. After Power Apps, we move on to Power Automate, and we'll add Excel videos too.
- Shorts that explain one Power Platform or Excel idea in under a minute, with a simple everyday example.

💡 Our promise: no jargon, no rushing. Just clear steps and real examples you can use at work.

🔗 Learn more
- Power Platform documentation (Microsoft Learn): https://learn.microsoft.com/power-platform/
- Free beginner course, Introduction to Microsoft Power Platform (PL-900): https://learn.microsoft.com/training/courses/pl-900t00

FlowPilot (youtube.com/@powerflowpilot): Power Platform for Beginners. Learn • Automate • Innovate.

#PowerPlatform #LearnPowerPlatform #PowerApps #PowerAutomate #PowerBI #CopilotStudio #Excel #ExcelTips #LowCode #LearnOnYouTube #TechEducation
------------------------------------------------------------

## Tags
flowpilot, power platform, microsoft power platform, power platform for beginners, learn power platform, power apps, powerapps, power apps tutorial, power apps for beginners, excel for beginners, excel tutorial, power automate, powerautomate, power bi, powerbi, copilot studio, excel, excel tips, low code, no code, microsoft 365, tech education, learn online, channel trailer

## Before you publish
- [ ] Visibility set to Public, then set as the channel trailer (see above).
- [ ] Altered or synthetic content: the narration is an AI voice over animations; check YouTube's current guidance on the upload screen.
- [ ] Pin a comment: "What would you like to build or automate first?"

## Narration script (voice: af_heart)
1. Welcome to FlowPilot! This is where we learn Microsoft Power Platform, and Excel too, step by step, in plain English.
2. Maybe you'd love to build your own app, automate a boring task, or finally make sense of your data, but you're not a developer. Good news: you don't need to be one.
3. Here, we cover the whole Power Platform family. Power Apps, to build apps. Power Automate, to automate everyday work. Power BI, to understand your data. And Copilot Studio, to create your own AI agents.
4. In our Power Apps for Beginners series, we start from the very first click. Each video builds on the one before, so you can follow along at your own pace. After Power Apps, we'll move on to Power Automate, and we'll add Excel videos too.
5. Short on time? Our Shorts explain one Power Platform or Excel idea in under a minute, with a simple, everyday example.
6. No jargon, and no rushing. Just clear steps and real examples you can use at work.
7. So grab a coffee, open your browser, and let's start learning together. Welcome aboard!

## How it was made
Scripts in `scripts/`: `blocks.json` (narration), `brand_lib.py` (drawing helpers from channel-branding v2), `render_welcome.py`. Narration with `concept-shorts/scripts/tts_short.py` (write "Flow Pilot" for the voice), music with `powerapps-portal-video/scripts/music.py`, mix with `powerapps-series/scripts/mix_day2.py`. Render takes about 40 s.
