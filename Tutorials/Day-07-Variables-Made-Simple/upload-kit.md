# YouTube upload kit: Day 7 "Variables Made Simple" (FlowPilot)

Status: approved on Dec 27, 2026. Length 6:09. Chapter times come from the final edit. On YouTube: https://youtu.be/Gl6mX_xRAuo.
Files: `power-apps-variables-day07.mp4` and `thumbnail.png`.
Playlist: Power Apps for Beginners (Full Course). Category: Education. Audience: not made for kids.
Format: follows `../upload-kit-template.md`.

## Title (pick one, recommended first)
1. Power Apps Variables Explained (Set, UpdateContext) | Power Apps Tutorial for Beginners
2. Global vs Context Variables in Power Apps, Made Simple | Power Apps for Beginners
3. Teach Your Power App to Remember Things | Power Apps for Beginners

## Description (copy everything between the lines)
------------------------------------------------------------
Learn what variables are in Power Apps and how to use them: a global variable with Set, a screen-only context variable with UpdateContext, and OnVisible to reset a value when a screen opens. Perfect if you've never used Power Apps before: no coding experience needed, one small step at a time.

This video is part of our free Power Apps for Beginners course on FlowPilot.

🧭 What we do in this video
1. What a variable is, with an everyday picture (sticky notes)
2. Make a global variable: Set(gblUserName, txtName.Text)
3. Make a long formula easier to read with Format text
4. Use the variable on another screen: "Hello, " & gblUserName & "!"
5. Make a context variable: UpdateContext({locWaves: locWaves + 1})
6. Show the count in a label: "Waves: " & locWaves
7. Reset it each time the screen opens with OnVisible
8. Test the app in Play
9. Find every variable in the Variables pane

⏱️ Chapters
0:00 Intro
0:33 What is a variable?
0:59 A global variable with Set
1:45 Tip: Format text
2:20 A context variable with UpdateContext
3:11 Show the count in a label
3:55 Reset with OnVisible
4:28 Try it in Play
5:06 The Variables pane
5:34 Recap

💡 Good to know
- Everything we type in the video (names, messages, screen names) is only an example: use your own. If you rename a screen or control, use your name in the formulas too. Function names like Navigate, Set or If must be typed exactly as shown.
- Global variables (Set) work on every screen. Context variables (UpdateContext) work on one screen only.
- Every variable starts empty when the app opens, and is cleared when the app closes.
- A semicolon ; between two formulas means "do this, then that".
- Name prefixes like gbl and loc make it easy to tell variables apart.

🔗 Helpful links
- Power Apps (sign in here): https://make.powerapps.com
- Microsoft Learn: Understand variables in canvas apps: https://learn.microsoft.com/power-apps/maker/canvas-apps/working-with-variables
- Microsoft Learn: Set function: https://learn.microsoft.com/power-platform/power-fx/reference/function-set
- Microsoft Learn: UpdateContext function: https://learn.microsoft.com/power-platform/power-fx/reference/function-updatecontext
- Need an account? Try Power Apps free for 30 days (work or school account): https://learn.microsoft.com/power-apps/maker/signup-for-powerapps

📺 Power Apps for Beginners course
- Previous video: Screens and Moving Between Them: https://youtu.be/Vp2BKMzgJNc
- Next video: Making Decisions with If and Switch: coming next in the series

FlowPilot (youtube.com/@powerflowpilot) teaches Power Platform for beginners: Power Apps, Power Automate, Copilot Studio and Power BI, explained simply.

#PowerApps #PowerAppsTutorial #PowerPlatform #LowCode #FlowPilot
------------------------------------------------------------

## Tags
power apps, powerapps, power apps tutorial, power apps tutorial for beginners, power apps for beginners, microsoft power apps, power apps variables, power apps set function, power apps updatecontext, global variable power apps, context variable power apps, power apps onvisible, power fx, canvas app, make.powerapps.com, power platform, power platform for beginners, low code, no code, flowpilot

## Before you publish
- [x] Chapter times filled in from the final edit and checked (each at least 10 s apart).
- [x] Trim the step list and chapters if any scene was cut in editing.
- [x] If the recording used txtName.Value or a different separator, update the step list.
- [x] Paste the link to the screens video. (Check it is public before publishing this one.)
- [ ] Pin a comment: "What would you like your app to remember? Tell us and we might use it in a future video."
