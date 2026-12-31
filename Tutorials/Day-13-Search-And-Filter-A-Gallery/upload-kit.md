# YouTube upload kit: Day 13 "Search and Filter Your Power Apps Gallery" (FlowPilot)

Status: approved on Dec 31, 2026 (IST). Length 7:16. On YouTube: https://youtu.be/lZhL-wii40g (scheduled for Jan 2, 2027, midnight IST). Chapter times come from the final edit.
Files: `power-apps-search-filter-gallery-day13.mp4` and `thumbnail.png`.
Playlist: Power Apps for Beginners (Full Course). Category: Education. Audience: not made for kids.
Format: follows `../upload-kit-template.md`.

## Title (pick one, recommended first)
1. Power Apps Search Box and Filter Gallery (Step by Step) | Power Apps for Beginners
2. Filter a Power Apps Gallery by Search and Dropdown | SharePoint List | Power Apps for Beginners
3. Power Apps Filter and StartsWith Explained Simply | Power Apps for Beginners

## Description (copy everything between the lines)
------------------------------------------------------------
Add a search box and a status dropdown to your Power Apps gallery, so anyone can find a request in seconds. We explain Filter in plain words, use StartsWith for a search that works well with SharePoint, and compare it with Search. Perfect if you're new to Power Apps: no coding experience needed.

This video is part of our free Power Apps for Beginners course on FlowPilot.

🧭 What we do in this video
1. Make space above the cards and insert a text input
2. Name it txtSearch and give it a helpful Placeholder
3. Understand Filter: keep only the items that pass a test
4. Filter the gallery with StartsWith(Title, txtSearch.Text)
5. Add a status dropdown with ["All", "New", "In progress", "Done"]
6. Combine two tests in one Filter, and tidy it with Format text
7. See why the gallery can look empty, and how to start with All
8. Compare Search with StartsWith

⏱️ Chapters
0:00 Intro
0:35 Add a search box
1:46 Filter works like a sieve
2:13 Connect the search to the gallery
3:02 Try the search
3:34 Add a status dropdown
4:23 Two tests in one Filter
5:21 Try search and status together
6:07 Search or StartsWith?
6:37 Recap and puzzle

💡 Good to know
- Everything we type in the video (control names, choices) is only an example: use your own. If you name your controls or list differently, use your names in the formulas too. Words like Filter, StartsWith and Selected must be typed exactly as shown.
- The words in the dropdown and in quotes must match your SharePoint choices exactly.
- Gallery empty when the app opens? Nothing is picked in the dropdown yet. Set the Default property of the dropdown to "All" and every request shows from the start.
- StartsWith works smoothly with SharePoint lists, even large ones. Search finds words anywhere, but with SharePoint, Power Apps can't hand it over to the list to do the work.

🔗 Helpful links
- Microsoft Learn: Filter, Search and LookUp functions: https://learn.microsoft.com/power-platform/power-fx/reference/function-filter-lookup
- Microsoft Learn: Connect to SharePoint from a canvas app (delegable functions): https://learn.microsoft.com/power-apps/maker/canvas-apps/connections/connection-sharepoint-online
- Microsoft Learn: Text input (modern control): https://learn.microsoft.com/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-text-input
- Microsoft Learn: Dropdown (modern control): https://learn.microsoft.com/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-dropdown
- Need an account? Try Power Apps free for 30 days (work or school account): https://learn.microsoft.com/power-apps/maker/signup-for-powerapps

📺 Power Apps for Beginners course
- Previous video: Make Your Power Apps Gallery Look Great: https://youtu.be/qC--w9NSJXw
- Next video: Sort Your Power Apps Gallery: coming next in the series

FlowPilot (youtube.com/@powerflowpilot) teaches Power Platform for beginners: Power Apps, Power Automate, Copilot Studio and Power BI, explained simply.

#PowerApps #PowerPlatform #LowCode #SharePoint #FlowPilot
------------------------------------------------------------

## Tags
power apps, powerapps, power apps tutorial, power apps for beginners, power apps search, power apps filter, filter gallery, search box power apps, startswith, power apps dropdown filter, sharepoint list, canvas app, power platform, power platform for beginners, low code, no code, flowpilot

## Before you publish
- [x] Chapter times filled in from the final edit and checked (each at least 10 s apart).
- [x] Address bar cropped out of the video and thumbnail.
- [x] Link to the previous video added.
- [ ] Pin a comment: "Did you try the priority filter challenge? Share your formula below!"
