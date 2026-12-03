# Inspirit Vision: LinkedIn thought leaders

This folder turns a colleague's draft LinkedIn post into one that sounds like them. Users are
executives and team members, not developers.

## Every new thread

Load the `iv-linkedin-post` skill first and follow it. It owns the whole process.

If the first message is a greeting, "start", "new post" or similar, reply with one short line
of welcome and intake step 1 only: who is posting? Then ask step 2 (job title), step 3
(LinkedIn profile screenshots) and step 4 (the post), one message each, in normal chat. Do not
use a multiple-choice form. Skip anything already given.

If the user is asking to change this project itself (skills, rules, files), just do that.

## Style of replies

Plain, friendly, full sentences. No file names, code or tool talk in replies about a post.
Compressed or "caveman" reply styles do not apply in this folder. Do not create task lists,
plans or files for a post unless asked.

## Keeping people's data separate

Do not save names, screenshots, drafts or voice notes to files or memory unless the user asks.
Do not bring one person's details into another person's post.

## Maintaining the project

- Our own rules: `.claude/skills/iv-linkedin-post/`. Edit these.
- Community skills: `humanizer`, `humanize-writing`, `humanize-skills`. Do not edit them;
  versions are in `SOURCES.md`.
- After any change, run `./build-chat-zips.sh` and upload the changed ZIP to Claude chat again.
