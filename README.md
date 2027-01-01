# Tiento · Alpha

Can you hear where a phrase turns the corner? Take the first four bars of *Lantern Steps*, slow them down and follow the melody from the staff to the guitar neck.

**[Try the practice preview](https://arccipher0.github.io/tiento/)** · [Download the score](Lantern-Steps.musicxml) · [Watch the film](Lantern-Steps.mp4)

Tiento is a classical guitar practice studio for the browser. I wanted to see the next note without losing my place in the music. In the studio, the score, fretboard and nylon-string playback follow the same clock.

## Play along

I wrote *Lantern Steps* in D major for this preview. It has twelve bars in 3/4. Tap a bar to start there. Turn on the four-bar loop and drop the tempo from 90 to 60 BPM. When the phrase feels comfortable, turn the loop off and play through.

This page pairs a recording of the alpha with live playback controls and a moving bar guide. The studio’s practice journal and full library stay local.

## Inside the study

[miniature.py](miniature.py) writes the melody and bass as separate voices, with a string and fret for each note. It checks that each voice fills the bar. Run it with Python 3.10 or later to regenerate the MusicXML file. It uses only the standard library.

Open index.html beside the film and poster to run the preview offline. The first note lands 75 milliseconds into the film. At 90 BPM, each bar lasts two seconds. The guide follows media time, so it stays in step when you change speed.
