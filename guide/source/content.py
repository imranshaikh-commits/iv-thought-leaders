# {curly braces} mark the words that give a post away. Grades: 3 strong, 2 medium, 1 weak.
# shape: a drawing of the text. g grey words, o the sign, x crossed out, . gap, - dash, c dot, ? ! # * literal; / new line.
GROUPS = [
 ("It says a lot and tells you nothing", "Content", "Read the post and ask what happened. If you cannot answer, look for these eight."),
 ("The sentences come off a production line", "Sentences", "These are habits of construction. They show up whatever the topic is."),
 ("It performs for the feed", "Performance", "LinkedIn taught people these moves first. Chatbots learned them and never stopped."),
 ("It leaves fingerprints", "Leftovers", "Formatting and stray text. Some are near-certain giveaways, others are only habits."),
]
# nickname, plain name, grade, tell, AI version, human version, shape
SIGNS = [
 ("The Town Crier","Inflated importance",3,"An ordinary event is announced as a turning point.",
  "Our new Pune lab {marks a pivotal moment} in the {evolving landscape} of identity security.",
  "We opened a test lab in Pune. Engineers can break an upgrade there before a client ever sees it.","g20.o74/g40.o34"),
 ("The Hanger-On","The -ing ending",3,"A phrase ending in -ing is bolted on to sound like analysis.",
  "We automated leaver access{, ensuring compliance and fostering trust}.",
  "We automated leaver access. Accounts now close the same day HR ends the contract.","g44/g30.o60"),
 ("The Blur Tool","Smoothed-out specifics",3,"Real facts are swapped for words that fit any company.",
  "We helped a {leading client} achieve {significant improvements} across {various systems}.",
  "An airline's cabin crew had four passwords each. Now they have one.","g14.o30.g10.o36/o24.g20.o30"),
 ("The Anonymous Source","Vague authority",2,"Unnamed experts arrive to agree with the writer.",
  "{Experts agree} that passwordless is the future.",
  "Our help desk handled 212 password resets in October. That is my case for passkeys.","o26.g60/g70"),
 ("The Vague Acquaintance","Vague connection",2,"Two things are linked and you never learn how.",
  "Priya has been {associated with} several privileged access programmes.",
  "Priya ran the privileged access rollout at two banks.","g30.o16.g40"),
 ("The Debate Starter","Claims of wide influence",2,"Something small is said to have shaped a conversation.",
  "Our webinar {sparked important conversations about} trust and identity.",
  "Forty people stayed after the webinar to argue about service accounts.","g16.o44.g28/g50"),
 ("The Sunset","Challenges, then a bright future",2,"Trouble is mentioned, then waved away with optimism.",
  "{Despite these challenges, the future} of IAM {looks bright}.",
  "We still have 60 applications to move. The next ten go live in March.","g80/g60/o46"),
 ("The Brochure","Advert language",2,"Adjectives do the work that a description should do.",
  "Our {cutting-edge} platform delivers {seamless}, {world-class} access.",
  "Staff open one page and ask for access. Their manager gets a message and says yes or no.","g10.o24.g16.o22.o20"),

 ("The Contrarian","Not X but Y",3,"It knocks down a claim nobody made, so the next one sounds deep.",
  "Zero Trust {isn't a product, it's a mindset}.",
  "You can buy every Zero Trust product on the market and still have a shared admin password.","g14.x34.o38"),
 ("The Hat-Trick","The rule of three",2,"Words, phrases and examples always arrive in threes.",
  "Identity must be {secure, scalable, and seamless}.",
  "Identity has to survive Monday morning, when everyone signs in at nine.","g18.o22.o22.o22"),
 ("The Verb Dodger","Avoiding \"is\" and \"has\"",2,"Simple verbs are dressed up for a job interview.",
  "SHIVA {serves as} our support assistant and {boasts} Jira integration.",
  "SHIVA is our support assistant. It works with Jira.","g18.o18.g34/g10.o16.g30"),
 ("The Quizmaster","Question, then answer",2,"The writer asks a question only to answer it a second later.",
  "{So why do access reviews fail? Because} nobody reads them.",
  "Access reviews fail because nobody reads them. Give a manager 300 lines and they will click Approve All.","o44?/g60"),
 ("The Thesaurus","Swapping synonyms",2,"One thing gets a new name in every sentence.",
  "The {platform} is live. This {solution} is fast. The {offering} scales.",
  "The platform is live. It is fast, and it held up on payday.","g8.o24.g20/g8.o30.g14/g8.o18.g26"),
 ("The Metronome","Even rhythm",2,"Sentence after sentence lands at the same length.",
  "{We reviewed the access model last month. We found many accounts without owners. We removed them over two weekends.}",
  "We reviewed the access model last month and found 90 accounts that belonged to nobody, including one called test_final_2. Gone now.","o70/o70/o70"),
 ("The Word Collector","AI vocabulary",2,"Certain words turn up far more often than people use them. See the word wall.",
  "We {leverage} {robust} controls to {foster} a {vibrant} security culture.",
  "We turned on MFA for contractors first, because they were getting most of the phishing.","g8.o18.o14.g12.o14.o18"),
 ("The Usher","Transition pile-up",1,"A formal linking word shows you to every seat.",
  "{Additionally}, we moved to Okta. {Moreover}, we trained the team. {Furthermore}, costs fell.",
  "We moved to Okta and trained the team. Costs fell too.","o24.g46/o20.g40/o28.g30"),

 ("The Drumroll","Staged reveal",3,"The writer announces a point before making it.",
  "{Here's the thing:} most breaches start with a login. {Let that sink in.}",
  "The attacker had a valid password, so no alarm went off.","o34/g70/o28"),
 ("The Success Reel","Humblebrag arc",3,"Zero to hero in two lines, with nothing in between.",
  "{Five years ago I couldn't spell IAM. Today} I lead a global practice.",
  "I failed my first SailPoint exam by two marks. I still have the email.","o12/g30/o78"),
 ("The Staircase","One-line paragraph stack",2,"Each sentence gets its own line, for suspense.",
  "{I joined the call.}\n{The client was silent.}\n{Then he spoke.}\n{Everything changed.}",
  "On the call, the client said nothing for a minute. Then he asked us to cancel the upgrade.","o30/o38/o24/o34"),
 ("The Press Release","Template announcement",2,"Thrilled, humbled, honoured. Nobody talks like this at lunch.",
  "{I'm thrilled and humbled to announce} our new partnership.",
  "We signed a directory recovery partner. I pushed for it after one restore took us four days.","o60!/g40"),
 ("The Applause Sign","Engagement bait",2,"The post asks for a reaction it has not earned.",
  "{Agree? Comment YES} and {tag someone} who needs this.",
  "If you run access reviews every quarter, what do you do about managers who never reply?","g70/g50/o20?"),
 ("The Encore","Summary ending",2,"The last line repeats the post in a wiser voice.",
  "{Ultimately, identity is about people.}",
  "The last orphaned account closed at 2 a.m. on Sunday.","g74/g60/o50"),
 ("The Disclaimer","Throat-clearing and hedging",2,"The writer backs away from the claim while making it.",
  "{It is important to note that} results {may potentially} vary.",
  "This worked for 20 applications. I have not tried it with 200.","o46.g16.o22"),
 ("The Confetti Cannon","Hashtag stack",1,"More hashtags than sentences.",
  "{#IAM #CyberSecurity #Leadership #Innovation #Growth #Mindset}",
  "#IAM #AccessReviews","#####/#####"),

 ("The Party Favours","Decorated lists",2,"Every line gets an emoji, a tick or a bold label.",
  "{🚀} Faster logins\n{✅} Better security\n{💡} Happier teams",
  "Logins got faster, and the help desk noticed before anyone else did.","c.g50/c.g44/c.g54"),
 ("The Asterisk Trail","Stray formatting code",3,"LinkedIn shows the asterisks that a chatbot uses for bold.",
  "{**Key takeaway:**} Clean your data first.",
  "Clean your data first.","**.o30.**.g30"),
 ("The Long Dash","Em dashes",1,"The most famous sign, and no longer the best. Newer models avoid it, so check for other signs too.",
  "Identity is hard {—} and getting harder {—} for everyone.",
  "Identity is hard, and it gets harder with every new application.","g26-g26-g22"),
 ("The Headline Act","Title Case Headings",1,"Every Main Word Gets A Capital. Plenty of companies do this too.",
  "{Five Lessons From Our Biggest Migration}",
  "Five lessons from our biggest migration","o16.o20.o12.o22"),
 ("The Curly Quote","Curly quotation marks",1,"Weak on its own, because phones and Word add them as well.",
  "The audit said {“}trust nobody{”}.",
  "The audit said \"trust nobody\".","g24.o6.g30.o6"),
 ("The Overheard Chat","Chatbot replies left in",3,"The chatbot's answer to you gets published to everyone.",
  "{Certainly! Here is a LinkedIn post about} privileged access:",
  "Nobody could tell me who owned the root password.","o80/g60/g70"),
 ("The Blank Space","Unfilled placeholders",3,"The template is still showing.",
  "Proud of the team at {[Company Name]} for {[achievement]}.",
  "Proud of Arjun, who found the bug on a Friday night.","g30.x34.g10.x24"),
 ("The Luggage Tag","Chatbot link tags",3,"The link says where it came from. Delete everything from the question mark.",
  "example.com/blog{?utm_source=chatgpt.com}",
  "example.com/blog","g44.o50"),
]
# [n] points to a sign by nickname
SPECIMEN = [
 "{🚀}[The Party Favours] In today's {evolving landscape}[The Town Crier], identity {isn't just security}[The Contrarian] {—}[The Long Dash] {it's trust}.",
 "{Here's the thing:}[The Drumroll] our latest migration {serves as}[The Verb Dodger] proof of {teamwork, innovation, and resilience}[The Hat-Trick]{, empowering clients to thrive}[The Hanger-On].",
 "{Experts agree}[The Anonymous Source] that {robust}[The Word Collector] governance matters.",
 "{Ultimately}[The Encore], {the future of identity is bright}[The Sunset].",
 "{Agree?}[The Applause Sign]",
 "{#IAM #CyberSecurity #Leadership #Innovation #Growth}[The Confetti Cannon]",
]
REWRITE = [
 "We moved 20 applications to SailPoint over one weekend. The applications behaved. The contractor list did not.",
 "It lived in a spreadsheet, and the person who kept it had left in 2021. So 14 people who no longer worked there could still sign in.",
 "We closed those accounts in an hour. Finding them took two weeks.",
 "If you have a migration coming up, find out who owns your contractor list before you book the weekend.",
]
WORDS = [
 ("Mid-2026 to now", "Newest models", "challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritise, quietly, steady, universally"),
 ("Mid-2025 to mid-2026", "", "emphasising, enhance, highlighting, showcasing"),
 ("Mid-2024 to mid-2025", "", "align with, bolstered, crucial, emphasising, enduring, enhance, fostering, highlighting, pivotal, showcasing, underscore, vibrant"),
 ("2023 to mid-2024", "The classics", "additionally, boasts, bolstered, crucial, delve, emphasising, enduring, garner, interplay, intricate, key, landscape, meticulously, pivotal, tapestry, testament, underscore, valuable, vibrant"),
]
SWAPS = [("leverage, utilise","use"),("delve into","look at"),("foster","build, encourage"),("showcase, underscore","show"),
 ("garner","get"),("enhance","improve, and say by how much"),("robust","say what it survived"),("seamless","say what the user does"),
 ("crucial, pivotal","important, or cut it"),("multifaceted","say what the parts are")]
TECH = "Authentication challenge, SAP landscape, security key, privileged access and SAML are real terms. Leave them alone."
BINGO = ["Identity is the new perimeter","In today's threat landscape","Threats are more sophisticated than ever","It's not if, but when",
 "Zero Trust is a journey","Humans are the weakest link","Security is everyone's responsibility","An enabler, not a blocker",
 "Robust security posture","Frictionless","Your trusted partner","End-to-end",
 "AI is a double-edged sword","Unlock the power of","Empowering organisations","A breach statistic with no source"]
INSTEAD = ["Why a migration stalled","What an access review turned up","A question an auditor asked","A design choice and what it cost","Something you changed your mind about"]
FALSE = ["Correct grammar","Formal or academic wording","A mix of casual and formal tone","Plain, dull prose","A claim with no source"]
KEEP = ["\"There is\", \"it has\", \"I was\"","Plain verbs: wrote, moved, tried","\"The first\" and \"the only\", when true","\"Very\", \"perhaps\" and \"tends to\"","Odd details, asides and mixed feelings"]
PROMPT = """Use the attached guide, "Telltale AI signs", as rules for how not to write.
In it, "AI version" lines are examples to avoid. "Human version" lines show the fix.

1. List every sign in my draft. Quote the exact words and give the sign's number.
2. Rewrite the draft in my voice, using the posts I wrote myself as the guide to how I sound.
3. Keep every fact, name and number. Do not invent any. If the draft needs a detail, ask me.
4. Check your rewrite against the guide again before you show it to me.

My job title:
Posts I wrote myself:
My draft:"""
CREDIT = "Adapted from Wikipedia, \"Wikipedia:Signs of AI writing\", revision 1389312341 (3 December 2026), by Wikipedia contributors. Several LinkedIn signs come from other writing guides and our own reading. Nicknames, grades and examples by Inspirit Vision; the people and stories in them are invented. Shared under CC BY-SA 4.0."
