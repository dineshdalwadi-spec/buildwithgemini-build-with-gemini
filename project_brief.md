# My agent: Mindful Journal & Mood Companion
One-liner: A conversational agent that helps users log daily reflections, track mood trends, and review past entries with a catalog of journal entries.

Tool coverage:
- Memory: Remembers user's personal context, recurring life themes, goals, and emotional baseline across sessions.
- Tools: save_diary_entry (save entry with date, text, tags, mood rating), search_diary_entries (filter by date, mood tag, or keyword)
- Catalog/UI: Journal entries rendered as rich A2UI cards (Date, Mood Tag, Reflection Preview)
- Image gen: Generates a daily mood reflection illustration matching the entry's emotional theme
- Sandbox: Computes monthly mood trend statistics and sentiment analysis

Core rails (everyone): memory, tools, eval, deploy, frontend
My stretch menu (pick later): A2UI card catalog, image generation for daily mood art, code sandbox for mood stats
First eval question: "I had a stressful day at work today but made progress on my presentation. Can you save a diary entry for today with tag 'work' and log my mood as cautious optimism?"
