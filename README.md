# Inspirit Vision: LinkedIn thought leaders

Give Claude your draft LinkedIn post. It shows you every sign of AI writing in it, then offers
three versions that sound like you.

It asks four questions, one at a time: who is posting, job title, screenshots of your LinkedIn
profile, and the post (text, image or both). Use a new chat for each person.

## Set it up

Pick one. You only do this once.

### A. Claude Code (desktop app), the quick way

Start a new thread and paste this, with the link to this page added at the end:

> Download this GitHub repository into a new folder on my computer called IV-Thought-Leaders.
> Read its README, then tell me how to open a new thread in that folder.

Open a new thread in that folder, accept the trust prompt, and type `start`.

### B. Claude chat (claude.ai or the phone app)

Claude chat cannot install this from a link, so you upload four files.

1. On this page, choose **Code**, then **Download ZIP**, and unzip it.
2. In Claude's settings, make sure code execution is on. Then find Skills and upload each of the
   four ZIP files in the `chat-project` folder. Upload them as they are, without unzipping them.
3. Create a Project. Paste the text of `chat-project/PROJECT-INSTRUCTIONS.md` into its
   instructions.
4. Open a new chat in the Project and type `start`.

On a Team or Enterprise plan, an admin may be able to add the skills for everyone.

### C. Any other AI assistant

Attach `guide/Telltale-AI-Signs-for-AI.md` and paste the prompt from the last page of
`guide/Telltale-AI-Signs.pdf`. This gives you the rules without the guided questions.

## If you are Claude and someone gave you this link

- **You can use files and a terminal:** clone or download the repository into a new folder in a
  place the person agrees to. Do not copy its skills or settings into their global Claude
  configuration. Tell them to open a new thread in that folder and type `start`.
- **You cannot:** walk them through option B, one step at a time.

## Your data

Nothing you enter is saved into this folder unless you ask. Do not commit drafts, screenshots or
client details to this repository.

## Changing the rules

- Our rules and industry notes are in `.claude/skills/iv-linkedin-post`. After a change, run
  `./build-chat-zips.sh`. People using Claude chat then need to upload the new ZIP.
- The guide's text is in `guide/source/content.py`. Run `python3 build.py` from `guide/source`
  to rebuild the PDF and the text version together. This needs a Mac with Google Chrome.

## Credits and licences

See `SOURCES.md`. The Inspirit Vision name and logo belong to Inspirit Vision and are not covered
by the open licences.
