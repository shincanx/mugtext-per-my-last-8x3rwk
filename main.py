"""Per My Last Refill: a tiny 3 p.m. dispatch from an empty mug.

The scene is deliberately small: one desk, one drained cup,
and an afternoon brain asking for its credentials back.
Instead of a plain reminder, the mug behaves like an inbox.
It sends the sort of message office software sends all day.
A password reset is familiar, urgent, and faintly accusatory.
That familiarity is the joke's engine and its timing device.
At three, nobody needs a lecture about hydration or focus.
They need a refill, preferably before the next meeting starts.
So the mug frames caffeine as the only valid recovery method.
Unlocking afternoon-you sounds grander than making coffee.
Yet everyone who has stared at a spreadsheet knows the feeling.
Morning-you had plans, tabs, and unreasonable confidence.
Afternoon-you inherits the tabs and negotiates with the clock.
The code metaphor lets that split personality stay playful.
It also avoids turning the mug into a motivational poster.
No sunrise, no hustle slogan, no ceramic life coach.
Just a security notice from the most honest object nearby.
The expiry condition is where the office comedy lands.
Emails beginning with a certain phrase signal a mood shift.
That phrase is polite on the surface and pointed underneath.
It means patience has left the thread, if not the building.
By then, even a refill may arrive too late for diplomacy.
The deadline is therefore social, not technical.
One sentence carries the sender, the hour, and the remedy.
Another carries the consequence of waiting too long.
Together they mimic a system alert with a human pulse.
The number three anchors the text in a specific daily dip.
A vague afternoon would be softer and much less memorable.
The reset request gives the empty mug a clear motive.
It is not haunting the desk; it is requesting maintenance.
It knows the user, the password, and the likely failure mode.
That intimacy makes the object feel oddly observant.
A mug sees the first coffee, the cold second coffee,
the water that was supposed to replace both,
and the exact moment optimism becomes copyediting.
It has earned the right to send one blunt notification.
The humour stays dry because the wording stays procedural.
There is no exclamation mark begging for a laugh.
The flat tone lets readers supply their own office voice.
Some will hear a help desk; others, a passive-aggressive peer.
Either reading keeps the refill at the centre.
The entry is short enough to land like a phone buzz.
It asks for one action and offers one narrow window.
That economy suits a text message from crockery.
Extra explanation would make the mug sound needy.
A single refill is a modest, achievable quest.
It promises access, not enlightenment or productivity.
Afternoon-you is not a better self, merely a reachable one.
That modest promise keeps the joke grounded.
The final clause turns inbox etiquette into a countdown.
Once those emails start, the account is effectively locked.
Not by software, but by tone, fatigue, and frayed goodwill.
The mug understands both systems surprisingly well.
It also knows a refill is cheaper than an apology draft.
So the message arrives before the sentence nobody can unsend.
That is the whole drama, compressed into a notification.
The program below does the simplest possible job.
It stores the exact entry text and prints the same text.
No decoration is added, because timing is the decoration.
The mug has spoken; the kettle can take it from here.
Revision note: the wording was tightened after a first run
so the alert reads colder, shorter, and more help-desk-like,
while the refill remains the only recovery option offered.
Nothing in the scene needs a second character or prop.
The empty cup, the inbox, and the hour do all the work.
"""

import os
from pathlib import Path

TEXT = "Password reset from your mug at 3: to unlock afternoon-you, enter one refill. Code expires when your emails start with 'per my last'."


def main() -> None:
    output_path = Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "entry.txt"
    output_path.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
