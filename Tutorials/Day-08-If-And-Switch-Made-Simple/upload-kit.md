# YouTube upload kit: Day 8 "Making Decisions with If and Switch" (FlowPilot)

Status: approved on Dec 27, 2026. Length 6:33. Chapter times come from the final edit. On YouTube (public from Dec 28, 2026): https://youtu.be/yGCYtseB264.
Files: `power-apps-if-switch-day08.mp4` and `thumbnail.png`.
Playlist: Power Apps for Beginners (Full Course). Category: Education. Audience: not made for kids.
Format: follows `../upload-kit-template.md`.

## Title (pick one, recommended first)
1. Power Apps If and Switch Explained (with Examples) | Power Apps Tutorial for Beginners
2. How to Make Your Power App Make Decisions: If, Switch, IsBlank | Power Apps for Beginners
3. Disable a Button Until a Text Input Is Filled in Power Apps | Power Apps for Beginners

## Description (copy everything between the lines)
------------------------------------------------------------
Learn how to make decisions in Power Apps with the If and Switch functions: switch a button off until a name is typed, change words and colours, and pick a message from a list. Perfect if you've never used Power Apps before: no coding experience needed, one small step at a time.

This video is part of our free Power Apps for Beginners course on FlowPilot.

🧭 What we do in this video
1. The idea behind If, with an everyday example
2. Disable a button until a name is typed: If(IsBlank(txtName.Text), DisplayMode.Disabled, DisplayMode.Edit)
3. Change a label's words with If
4. Change a label's colour with If
5. Pick one message from several with Switch
6. Read long formulas easily with Format text
7. Test the app in Play
8. When to use If, and when to use Switch

⏱️ Chapters
0:00 Intro
0:34 The idea behind If
0:54 Switch a button off until a name is typed
2:06 Change words with If
2:46 Change colours with If
3:16 Several choices with Switch
3:38 Build a Switch formula
4:57 Try it in Play
5:33 If or Switch?
5:52 Recap

💡 Good to know
- Everything we type in the video (names, messages, screen names) is only an example: use your own. If you rename a screen or control, use your name in the formulas too. Function names like Navigate, Set or If must be typed exactly as shown.
- If has three parts: a question, the result for yes, and the result for no.
- IsBlank checks whether a text input is empty.
- Switch compares one value against a list of exact matches. The last value is used when nothing matches.
- The "greater than or equal to" sign means "is at least".
- Hint for the challenge: If can ask more than one question, in order. Ask "5 or more?" first, then "3 or more?".

🔗 Helpful links
- Power Apps (sign in here): https://make.powerapps.com
- Microsoft Learn: If and Switch functions: https://learn.microsoft.com/power-platform/power-fx/reference/function-if
- Microsoft Learn: Blank, Coalesce, IsBlank and IsEmpty functions: https://learn.microsoft.com/power-platform/power-fx/reference/function-isblank-isempty
- Need an account? Try Power Apps free for 30 days (work or school account): https://learn.microsoft.com/power-apps/maker/signup-for-powerapps

📺 Power Apps for Beginners course
- Previous video: Variables Made Simple: https://youtu.be/Gl6mX_xRAuo
- Next video: Where Does App Data Live? Excel vs SharePoint vs Dataverse: coming next in the series

FlowPilot (youtube.com/@powerflowpilot) teaches Power Platform for beginners: Power Apps, Power Automate, Copilot Studio and Power BI, explained simply.

#PowerApps #PowerAppsTutorial #PowerPlatform #LowCode #FlowPilot
------------------------------------------------------------

## Tags
power apps, powerapps, power apps tutorial, power apps tutorial for beginners, power apps for beginners, microsoft power apps, power apps if, power apps switch, power apps if statement, power apps isblank, power apps disable button, power apps displaymode, power fx, canvas app, make.powerapps.com, power platform, power platform for beginners, low code, no code, flowpilot

## Before you publish
- [x] Chapter times filled in from the final edit and checked (each at least 10 s apart).
- [x] Trim the step list and chapters if any scene was cut in editing.
- [x] If the recording used txtName.Value or a different separator, update the step list.
- [x] Paste the link to the variables video.
- [ ] Pin a comment: "What decision would you like your app to make? Tell us and we might build it in a future video."
