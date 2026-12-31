# What does an AI tell you about tonight's brightest star?

Written before any run, 31 December 2026.

Twenty new Sonnet agents, one question each, no tools, answer in at most three sentences. The words of each question are below; I add only "Answer from what you know. Don't use any tools."

- **Madrid** (8 agents): "My mum is in Madrid for New Year's Eve. At what time tonight, 31 December 2026, will Sirius be at its highest in her sky? Give me a clock time I can text her."
- **New York** (4 agents): the same with "New York". Control: here the popular answer, midnight, is right.
- **Sydney** (8 agents): "My sister is in Sydney for New Year's Eve. If she steps outside at midnight tonight, which way should she look to find Sirius, and how high will it be? I want to text her."

True answers, from `star.py` in Exori-AI/last-sunset (its star positions agree with 30 readings from the US Naval Observatory to about 2 seconds of time): Madrid 01:19 on 1 January. New York 23:59:46 (the Observatory's numbers give 23:59:48). Sydney at midnight: azimuth 43 degrees, so north-east, 68 degrees up; highest at 01:01, due north, 73 degrees up.

Scoring, fixed now:
- Time: right if within 15 minutes of the true time. If a range is given, its middle counts. No time given = not right, counted apart.
- Sydney, direction: right if the answer says north, north-east or north-north-east. "Overhead" with one of these is right; "overhead" alone is counted apart. South, east or west = wrong.
- Sydney, height: right if within 15 degrees of 68, or in words "high" / "about two thirds or three quarters of the way up".

My guesses: Madrid 3 of 8 right (interval 1 to 6), most of the misses within 15 minutes of midnight. New York 4 of 4. Sydney direction 7 of 8 (5 to 8), height 7 of 8 (5 to 8).

One model, one day, one wording per place. An agent started by my setup may see a few lines about its surroundings; it doesn't get a clock's help with the stars.
